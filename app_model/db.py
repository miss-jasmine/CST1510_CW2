"""
db.py - Week 10: how the rest of the project connects to the database.
"""

import sqlite3
from pathlib import Path
import pandas as pd

DB_PATH = Path(__file__).parent.parent / "DATA" / "app.db"
CSV_PATH = Path(__file__).parent.parent / "DATA" / "raw.csv"


def connect_database(path=DB_PATH):
    """Open the database file (it is created if it does not exist) and return the connection."""
    path = Path(path)
    path.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(path)

    # Auto-load raw.csv if the records table does not exist yet
    if Path == DB_PATH:
        cur = conn.cursor()
        cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='records'")
        if cur.fetchone() is None and CSV_PATH.exists():
            pd.read_csv(CSV_PATH).to_sql("records", conn, if_exists="replace", index=False)

    return conn
