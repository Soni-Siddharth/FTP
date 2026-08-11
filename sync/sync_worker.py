import json
import mimetypes
import os
import threading
import time

import requests

import database
import sync_config

TABLE_COLUMNS = {
    "items": ["id", "name", "category", "image_path", "price_full", "price_half",
              "has_half_price", "updated_at", "deleted_at", "version"],
    "orders": ["id", "order_number", "customer_name", "customer_phone", "customer_address",
               "subtotal", "discount", "total", "date_time", "payment_method",
               "updated_at", "deleted_at", "version"],
    "order_items": ["id", "order_id", "item_id", "plate_type", "quantity", "price", "total",
                     "updated_at", "deleted_at", "version"],
    "tiffin_subscriptions": ["id", "customer_name", "customer_phone", "customer_address",
                              "category", "plan_type", "start_date", "end_date", "price",
                              "status", "updated_at", "deleted_at", "version"],
    "tiffin_logs": ["id", "subscription_id", "log_date", "meal_type", "quantity",
                     "updated_at", "deleted_at", "version"],
}


def _apply_change_locally(cursor, entity_type, operation, payload):
    if entity_type not in TABLE_COLUMNS:
        return

    if operation == "DELETE":
        # DELETE payloads may only carry {id, deleted_at, updated_at} rather
        # than the full row - applying it through the full-column upsert
        # below would overwrite name/category/etc with NULL. Just touch the
        # tombstone columns, guarded by last-write-wins; no-op if the row
        # doesn't exist locally.
        updated_at = payload.get("updated_at") or payload.get("deleted_at")
        deleted_at = payload.get("deleted_at")
        cursor.execute(f"""
            UPDATE {entity_type} SET deleted_at = ?, updated_at = ?
            WHERE id = ? AND ? >= updated_at
        """, (deleted_at, updated_at, payload.get("id"), updated_at))
        return

    cols = TABLE_COLUMNS[entity_type]
    placeholders = ", ".join("?" for _ in cols)
    col_list = ", ".join(cols)
    update_set = ", ".join(f"{c} = excluded.{c}" for c in cols if c != "id")
    values = [payload.get(c) for c in cols]
    cursor.execute(f"""
        INSERT INTO {entity_type} ({col_list})
        VALUES ({placeholders})
        ON CONFLICT(id) DO UPDATE SET {update_set}
        WHERE excluded.updated_at >= {entity_type}.updated_at
    """, values)


class SyncWorker:
    def __init__(self, interval_seconds=None, server_url=None):
        self.interval = interval_seconds or sync_config.SYNC_INTERVAL_SECONDS
        self.server_url = (server_url or sync_config.SYNC_SERVER_URL).rstrip("/")
        self.device_id = database.DEVICE_ID
        self.running = False
        self.thread = None
        # Item ids whose image has been confirmed uploaded this run - avoids
        # re-uploading the same file every cycle. Reset on app restart, which
        # just means one harmless re-upload per image, not a correctness issue.
        self._uploaded_images = set()

    def start(self):
        if self.running:
            return
        self.running = True
        self.thread = threading.Thread(target=self._run, daemon=True)
        self.thread.start()

    def stop(self):
        self.running = False

    def _run(self):
        while self.running:
            try:
                self.push_local_changes()
                self.pull_remote_changes()
                self.push_local_images()
                self.pull_missing_images()
            except requests.RequestException as e:
                print(f"[SyncWorker] Network error: {e}")
            except Exception as e:
                print(f"[SyncWorker] Error: {e}")
            for _ in range(self.interval * 10):
                if not self.running:
                    return
                time.sleep(0.1)

    def push_local_changes(self):
        conn = database.get_connection()
        conn.row_factory = None
        cursor = conn.cursor()
        try:
            cursor.execute("""
                SELECT id, entity_type, entity_id, operation, payload
                FROM sync_outbox WHERE synced_at IS NULL
                ORDER BY created_at ASC LIMIT 100
            """)
            pending = cursor.fetchall()
            if not pending:
                return

            payload = {
                "device_id": self.device_id,
                "changes": [
                    {"id": r[0], "entity_type": r[1], "entity_id": r[2], "operation": r[3], "payload": r[4]}
                    for r in pending
                ],
            }
            resp = requests.post(f"{self.server_url}/api/v1/sync/push", json=payload, timeout=15)
            if resp.status_code == 200:
                now = database.now_iso()
                cursor.executemany(
                    "UPDATE sync_outbox SET synced_at = ? WHERE id = ?",
                    [(now, r[0]) for r in pending],
                )
                conn.commit()
        finally:
            conn.close()

    def push_local_images(self):
        conn = database.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT id, image_path FROM items WHERE image_path IS NOT NULL AND deleted_at IS NULL")
            rows = cursor.fetchall()
        finally:
            conn.close()

        for item_id, image_path in rows:
            if item_id in self._uploaded_images:
                continue
            abs_path = os.path.join(database.BASE_DIR, image_path)
            if not os.path.exists(abs_path):
                continue
            try:
                with open(abs_path, "rb") as f:
                    data = f.read()
                content_type = mimetypes.guess_type(abs_path)[0] or "application/octet-stream"
                resp = requests.post(
                    f"{self.server_url}/api/v1/images/{item_id}",
                    params={"filename": os.path.basename(abs_path)},
                    data=data,
                    headers={"Content-Type": content_type},
                    timeout=30,
                )
                if resp.status_code == 200:
                    self._uploaded_images.add(item_id)
            except requests.RequestException:
                pass

    def pull_missing_images(self):
        # Backfill for images referenced by items that were already synced
        # (as rows) before this device ever had image-sync code, or before
        # the other device had uploaded the file yet - those items' change
        # events are already behind this device's sync cursor and will
        # never replay, so this has to scan current state, not the stream.
        conn = database.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT id, image_path FROM items WHERE image_path IS NOT NULL AND deleted_at IS NULL")
            rows = cursor.fetchall()
        finally:
            conn.close()

        for item_id, image_path in rows:
            if item_id in self._uploaded_images:
                continue
            self._download_missing_image(item_id, image_path)

    def _download_missing_image(self, item_id, image_path):
        if not image_path:
            return
        abs_path = os.path.join(database.BASE_DIR, image_path)
        if os.path.exists(abs_path):
            self._uploaded_images.add(item_id)
            return
        try:
            resp = requests.get(f"{self.server_url}/api/v1/images/{item_id}", timeout=30)
            if resp.status_code == 200:
                os.makedirs(os.path.dirname(abs_path), exist_ok=True)
                with open(abs_path, "wb") as f:
                    f.write(resp.content)
                self._uploaded_images.add(item_id)
        except requests.RequestException:
            pass

    def pull_remote_changes(self):
        conn = database.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT value FROM sync_state WHERE key = 'last_seq'")
            row = cursor.fetchone()
            last_seq = int(row[0]) if row else 0

            resp = requests.get(
                f"{self.server_url}/api/v1/sync/pull",
                params={"device_id": self.device_id, "last_seq": last_seq},
                timeout=15,
            )
            if resp.status_code != 200:
                return

            data = resp.json()
            changes = data.get("changes", [])
            new_seq = data.get("new_seq", last_seq)

            for change in changes:
                try:
                    payload = json.loads(change["payload"])
                except (json.JSONDecodeError, TypeError):
                    continue
                _apply_change_locally(cursor, change["entity_type"], change["operation"], payload)
                if change["entity_type"] == "items" and change["operation"] != "DELETE" and payload.get("image_path"):
                    self._download_missing_image(change["entity_id"], payload["image_path"])

            cursor.execute("""
                INSERT INTO sync_state (key, value) VALUES ('last_seq', ?)
                ON CONFLICT(key) DO UPDATE SET value = excluded.value
            """, (str(new_seq),))
            conn.commit()
        finally:
            conn.close()
