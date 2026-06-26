import sqlite3
import os

DB_FILE = "data/datasus.db"
SQL_FILE = "migrations/000_randoms.sql"

def init_db():
    os.makedirs("data", exist_ok=True)

    conn = sqlite3.connect(DB_FILE)
    conn.execute("PRAGMA foreign_keys = ON;")

    with open(SQL_FILE, "r", encoding="utf-8") as f:
        sql = f.read()

    conn.executescript(sql)
    conn.close()

    print("Sucesso!")

if __name__ == "__main__":
    init_db()