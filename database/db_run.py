from __future__ import annotations


from pathlib import Path
import sqlite3

BASE_DIR = Path(__file__).resolve().parent / "config"

def get_db_path() -> Path:
    return BASE_DIR / "STARDEW_DATABASE.db"


def get_schema_path() -> Path:
    return BASE_DIR / "schema.sql"


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(get_db_path())
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db() -> None:
    schema_sql = get_schema_path().read_text(encoding="utf-8")

    with get_connection() as conn:
        conn.executescript(schema_sql)

