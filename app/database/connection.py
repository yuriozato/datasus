import sqlite3
import os
from flask import current_app, g

DB_FILENAME = os.environ.get("APP_DB_FILE", "data/datasus.db")

def get_db():
    if "db" not in g:
        db_path = current_app.config.get("DB_FILE", DB_FILENAME)
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        conn = sqlite3.connect(db_path, detect_types=sqlite3.PARSE_DECLTYPES)
        conn.row_factory = sqlite3.Row
        conn.isolation_level = None
        conn.execute("PRAGMA journal_mode = WAL;")
        conn.execute("PRAGMA foreign_keys = ON;")
        g.db = conn
    return g.db

def close_db(e=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()