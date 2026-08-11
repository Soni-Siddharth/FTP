import sqlite3
import os
import sys
import uuid
import json
from datetime import datetime, timezone

if getattr(sys, "frozen", False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DB_PATH = os.path.join(BASE_DIR, "kitchen.db")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

DEVICE_ID_FILE = os.path.join(BASE_DIR, "device_id.txt")


def get_device_id():
    if not os.path.exists(DEVICE_ID_FILE):
        dev_id = f"device_{uuid.uuid4().hex[:8]}"
        with open(DEVICE_ID_FILE, "w") as f:
            f.write(dev_id)
        return dev_id
    with open(DEVICE_ID_FILE, "r") as f:
        return f.read().strip()


DEVICE_ID = get_device_id()


def new_id():
    return str(uuid.uuid4())


def now_iso():
    return datetime.now(timezone.utc).isoformat()


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def row_as_dict(cursor, table, row_id):
    """Fetch a row by id as a plain dict, using the same cursor/transaction."""
    cursor.execute(f"SELECT * FROM {table} WHERE id = ?", (row_id,))
    row = cursor.fetchone()
    if row is None:
        return None
    columns = [d[0] for d in cursor.description]
    return dict(zip(columns, row))


def record_change(cursor, entity_type, entity_id, operation, payload):
    """Queue a change for push-sync. Must run on the same cursor/transaction
    as the actual write so the outbox entry commits atomically with it."""
    cursor.execute("""
        INSERT INTO sync_outbox (id, entity_type, entity_id, operation, payload, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (new_id(), entity_type, entity_id, operation, json.dumps(payload), now_iso()))


def init_db():
    if not os.path.exists(ASSETS_DIR):
        os.makedirs(ASSETS_DIR)

    conn = get_connection()
    cursor = conn.cursor()

    # 1. Items table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS items (
        id TEXT PRIMARY KEY,
        name TEXT UNIQUE NOT NULL,
        category TEXT NOT NULL,
        image_path TEXT,
        price_full REAL NOT NULL,
        price_half REAL,
        has_half_price INTEGER DEFAULT 0,
        updated_at TEXT NOT NULL DEFAULT (datetime('now')),
        deleted_at TEXT,
        version INTEGER DEFAULT 1
    );
    """)

    # 2. Orders table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        id TEXT PRIMARY KEY,
        order_number INTEGER,
        customer_name TEXT NOT NULL,
        customer_phone TEXT NOT NULL,
        customer_address TEXT NOT NULL,
        subtotal REAL NOT NULL,
        discount REAL DEFAULT 0,
        total REAL NOT NULL,
        date_time TEXT NOT NULL,
        payment_method TEXT DEFAULT 'Pending',
        updated_at TEXT NOT NULL DEFAULT (datetime('now')),
        deleted_at TEXT,
        version INTEGER DEFAULT 1
    );
    """)

    # 3. Order Items table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS order_items (
        id TEXT PRIMARY KEY,
        order_id TEXT NOT NULL,
        item_id TEXT NOT NULL,
        plate_type TEXT NOT NULL,
        quantity INTEGER NOT NULL,
        price REAL NOT NULL,
        total REAL NOT NULL,
        updated_at TEXT NOT NULL DEFAULT (datetime('now')),
        deleted_at TEXT,
        version INTEGER DEFAULT 1,
        FOREIGN KEY (order_id) REFERENCES orders (id) ON DELETE CASCADE,
        FOREIGN KEY (item_id) REFERENCES items (id) ON DELETE CASCADE
    );
    """)

    # 4. Tiffin Subscriptions table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tiffin_subscriptions (
        id TEXT PRIMARY KEY,
        customer_name TEXT NOT NULL,
        customer_phone TEXT NOT NULL,
        customer_address TEXT NOT NULL,
        category TEXT DEFAULT 'Veg',
        plan_type TEXT NOT NULL,
        start_date TEXT NOT NULL,
        end_date TEXT,
        price REAL NOT NULL,
        status TEXT NOT NULL,
        updated_at TEXT NOT NULL DEFAULT (datetime('now')),
        deleted_at TEXT,
        version INTEGER DEFAULT 1
    );
    """)

    # 5. Tiffin Logs table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tiffin_logs (
        id TEXT PRIMARY KEY,
        subscription_id TEXT NOT NULL,
        log_date TEXT NOT NULL,
        meal_type TEXT NOT NULL,
        quantity INTEGER DEFAULT 1,
        updated_at TEXT NOT NULL DEFAULT (datetime('now')),
        deleted_at TEXT,
        version INTEGER DEFAULT 1,
        FOREIGN KEY (subscription_id) REFERENCES tiffin_subscriptions (id) ON DELETE CASCADE
    );
    """)

    # 6. Sync Outbox table (push queue, populated starting Phase 2)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sync_outbox (
        id TEXT PRIMARY KEY,
        entity_type TEXT NOT NULL,
        entity_id TEXT NOT NULL,
        operation TEXT NOT NULL,
        payload TEXT NOT NULL,
        created_at TEXT NOT NULL,
        synced_at TEXT,
        retry_count INTEGER DEFAULT 0,
        last_error TEXT
    );
    """)

    # 7. Sync State table (pull cursor, populated starting Phase 2)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sync_state (
        key TEXT PRIMARY KEY,
        value TEXT NOT NULL
    );
    """)

    conn.commit()
    conn.close()


if __name__ == "__main__":
    init_db()
    print("Database initialized at:", DB_PATH)
    print("Device ID:", DEVICE_ID)
