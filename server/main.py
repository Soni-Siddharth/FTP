import json
import os
from datetime import datetime

import asyncpg
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, Response
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Farm To Plate Sync Server")

DATABASE_URL = os.environ.get("DATABASE_URL", "postgresql://postgres:password@localhost:5432/kitchen_cloud_db")
# Render's DATABASE_URL uses the postgres:// scheme; asyncpg needs postgresql://
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

pool: Optional[asyncpg.Pool] = None

# Bump LATEST_VERSION (env var, no redeploy needed) each time a new
# installer is published to server/releases/. Clients compare this against
# their own bundled version.py to decide whether to show "Update Available".
LATEST_VERSION = os.environ.get("LATEST_VERSION", "1.0.4")
RELEASES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "releases")
INSTALLER_FILENAME = "FarmToPlate_Setup.exe"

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

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS items (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    image_path TEXT,
    price_full NUMERIC NOT NULL,
    price_half NUMERIC,
    has_half_price INT DEFAULT 0,
    updated_at TIMESTAMPTZ NOT NULL,
    deleted_at TIMESTAMPTZ,
    version INT DEFAULT 1
);

CREATE TABLE IF NOT EXISTS orders (
    id TEXT PRIMARY KEY,
    order_number INT,
    customer_name TEXT NOT NULL,
    customer_phone TEXT NOT NULL,
    customer_address TEXT NOT NULL,
    subtotal NUMERIC NOT NULL,
    discount NUMERIC DEFAULT 0,
    total NUMERIC NOT NULL,
    date_time TEXT NOT NULL,
    payment_method TEXT DEFAULT 'Cash',
    updated_at TIMESTAMPTZ NOT NULL,
    deleted_at TIMESTAMPTZ,
    version INT DEFAULT 1
);

CREATE TABLE IF NOT EXISTS order_items (
    id TEXT PRIMARY KEY,
    order_id TEXT NOT NULL,
    item_id TEXT NOT NULL,
    plate_type TEXT NOT NULL,
    quantity INT NOT NULL,
    price NUMERIC NOT NULL,
    total NUMERIC NOT NULL,
    updated_at TIMESTAMPTZ NOT NULL,
    deleted_at TIMESTAMPTZ,
    version INT DEFAULT 1
);

CREATE TABLE IF NOT EXISTS tiffin_subscriptions (
    id TEXT PRIMARY KEY,
    customer_name TEXT NOT NULL,
    customer_phone TEXT NOT NULL,
    customer_address TEXT NOT NULL,
    category TEXT DEFAULT 'Veg',
    plan_type TEXT NOT NULL,
    start_date TEXT NOT NULL,
    end_date TEXT,
    price NUMERIC NOT NULL,
    status TEXT NOT NULL,
    updated_at TIMESTAMPTZ NOT NULL,
    deleted_at TIMESTAMPTZ,
    version INT DEFAULT 1
);

CREATE TABLE IF NOT EXISTS tiffin_logs (
    id TEXT PRIMARY KEY,
    subscription_id TEXT NOT NULL,
    log_date TEXT NOT NULL,
    meal_type TEXT NOT NULL,
    quantity INT DEFAULT 1,
    updated_at TIMESTAMPTZ NOT NULL,
    deleted_at TIMESTAMPTZ,
    version INT DEFAULT 1
);

CREATE TABLE IF NOT EXISTS global_change_log (
    seq BIGSERIAL PRIMARY KEY,
    entity_type TEXT NOT NULL,
    entity_id TEXT NOT NULL,
    operation TEXT NOT NULL,
    origin_device_id TEXT NOT NULL,
    payload JSONB NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS item_images (
    item_id TEXT PRIMARY KEY,
    filename TEXT,
    content_type TEXT,
    data BYTEA NOT NULL,
    updated_at TIMESTAMPTZ DEFAULT NOW()
);
"""


@app.on_event("startup")
async def startup():
    global pool
    pool = await asyncpg.create_pool(DATABASE_URL, min_size=1, max_size=5)
    async with pool.acquire() as conn:
        await conn.execute(SCHEMA_SQL)


@app.on_event("shutdown")
async def shutdown():
    if pool:
        await pool.close()


@app.get("/")
async def root():
    return {"status": "ok", "service": "Farm To Plate Sync Server"}


class SyncChange(BaseModel):
    id: str
    entity_type: str
    entity_id: str
    operation: str
    payload: str  # JSON string


class PushRequest(BaseModel):
    device_id: str
    changes: List[SyncChange]


TIMESTAMP_COLUMNS = {"updated_at", "deleted_at"}


def _upsert_sql(table: str) -> str:
    cols = TABLE_COLUMNS[table]
    placeholders = ", ".join(f"${i + 1}" for i in range(len(cols)))
    col_list = ", ".join(cols)
    update_set = ", ".join(f"{c} = EXCLUDED.{c}" for c in cols if c != "id")
    return f"""
        INSERT INTO {table} ({col_list})
        VALUES ({placeholders})
        ON CONFLICT (id) DO UPDATE SET {update_set}
        WHERE EXCLUDED.updated_at >= {table}.updated_at
    """


def _parse_dt(value):
    # asyncpg requires an actual datetime object for timestamptz columns -
    # an explicit ::timestamptz cast on the placeholder does NOT help,
    # because Postgres still resolves the parameter's type to timestamptz
    # rather than falling back to text. SQLite sends plain date strings
    # (both "YYYY-MM-DD HH:MM:SS" and full ISO8601 with a "T" and offset),
    # both of which datetime.fromisoformat handles natively on Python 3.11+.
    if value is None or isinstance(value, datetime):
        return value
    return datetime.fromisoformat(value)


async def apply_change(conn, entity_type: str, operation: str, payload: dict):
    if entity_type not in TABLE_COLUMNS:
        return

    if operation == "DELETE":
        # DELETE payloads may only carry {id, deleted_at, updated_at} rather
        # than the full row - never run the full-column upsert for these,
        # since a fresh INSERT with the other columns NULL would violate
        # NOT NULL constraints, and an UPDATE would blank out real data.
        # Just touch the tombstone columns, guarded by last-write-wins, and
        # do nothing if the row doesn't exist locally yet.
        updated_at = _parse_dt(payload.get("updated_at")) or _parse_dt(payload.get("deleted_at"))
        deleted_at = _parse_dt(payload.get("deleted_at"))
        await conn.execute(f"""
            UPDATE {entity_type} SET deleted_at = $1, updated_at = $2
            WHERE id = $3 AND $2 >= updated_at
        """, deleted_at, updated_at, payload.get("id"))
        return

    cols = TABLE_COLUMNS[entity_type]
    values = [
        _parse_dt(payload.get(c)) if c in TIMESTAMP_COLUMNS else payload.get(c)
        for c in cols
    ]
    await conn.execute(_upsert_sql(entity_type), *values)


@app.post("/api/v1/sync/push")
async def push_changes(data: PushRequest):
    if pool is None:
        raise HTTPException(status_code=503, detail="Server not ready")

    processed = 0
    async with pool.acquire() as conn:
        async with conn.transaction():
            for change in data.changes:
                try:
                    payload_dict = json.loads(change.payload)
                except json.JSONDecodeError:
                    continue

                await apply_change(conn, change.entity_type, change.operation, payload_dict)

                await conn.execute("""
                    INSERT INTO global_change_log (entity_type, entity_id, operation, origin_device_id, payload)
                    VALUES ($1, $2, $3, $4, $5)
                """, change.entity_type, change.entity_id, change.operation, data.device_id, json.dumps(payload_dict))
                processed += 1

    return {"status": "success", "processed_count": processed}


@app.get("/api/v1/sync/pull")
async def pull_changes(device_id: str, last_seq: int = 0):
    if pool is None:
        raise HTTPException(status_code=503, detail="Server not ready")

    async with pool.acquire() as conn:
        rows = await conn.fetch("""
            SELECT seq, entity_type, entity_id, operation, payload
            FROM global_change_log
            WHERE seq > $1 AND origin_device_id != $2
            ORDER BY seq ASC LIMIT 500
        """, last_seq, device_id)

    changes = []
    max_seq = last_seq
    for r in rows:
        changes.append({
            "seq": r["seq"],
            "entity_type": r["entity_type"],
            "entity_id": r["entity_id"],
            "operation": r["operation"],
            "payload": json.dumps(dict(r["payload"])) if isinstance(r["payload"], dict) else r["payload"],
        })
        max_seq = max(max_seq, r["seq"])

    return {"changes": changes, "new_seq": max_seq}


@app.get("/api/v1/version")
async def get_version(request: Request):
    return {
        "latest_version": LATEST_VERSION,
        "download_url": str(request.base_url) + "api/v1/download/latest",
    }


@app.get("/api/v1/download/latest")
async def download_latest():
    installer_path = os.path.join(RELEASES_DIR, INSTALLER_FILENAME)
    if not os.path.exists(installer_path):
        raise HTTPException(status_code=404, detail="No installer published yet")
    return FileResponse(installer_path, media_type="application/octet-stream", filename=INSTALLER_FILENAME)


@app.post("/api/v1/images/{item_id}")
async def upload_image(item_id: str, request: Request, filename: str = ""):
    if pool is None:
        raise HTTPException(status_code=503, detail="Server not ready")

    data = await request.body()
    if not data:
        raise HTTPException(status_code=400, detail="Empty image body")
    content_type = request.headers.get("content-type", "application/octet-stream")

    async with pool.acquire() as conn:
        await conn.execute("""
            INSERT INTO item_images (item_id, filename, content_type, data, updated_at)
            VALUES ($1, $2, $3, $4, NOW())
            ON CONFLICT (item_id) DO UPDATE SET
                filename = EXCLUDED.filename,
                content_type = EXCLUDED.content_type,
                data = EXCLUDED.data,
                updated_at = NOW()
        """, item_id, filename, content_type, data)

    return {"status": "ok"}


@app.get("/api/v1/images/{item_id}")
async def download_image(item_id: str):
    if pool is None:
        raise HTTPException(status_code=503, detail="Server not ready")

    async with pool.acquire() as conn:
        row = await conn.fetchrow("SELECT content_type, data FROM item_images WHERE item_id = $1", item_id)

    if row is None:
        raise HTTPException(status_code=404, detail="No image for this item")

    return Response(content=bytes(row["data"]), media_type=row["content_type"] or "application/octet-stream")
