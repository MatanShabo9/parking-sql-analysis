"""Generate the synthetic parking dataset used in parking_sql_analysis.ipynb.

The data is fully synthetic (random, seed=42) — it does not come from any
real company. Running this module directly writes parking.db (SQLite);
the notebook imports build_connection() to get the same data in memory.
"""
import random
import sqlite3
from datetime import datetime, timedelta

CITIES = ["Tel Aviv", "Petah Tikva", "Herzliya", "Ramat Gan", "Haifa"]
CHANNELS = ["app", "app", "app", "web", "call_center"]  # app is 3x as likely


def build_connection(db_path=":memory:"):
    random.seed(42)
    con = sqlite3.connect(db_path)
    cur = con.cursor()
    cur.executescript(
        """
        CREATE TABLE users (user_id INTEGER PRIMARY KEY, city TEXT, joined_at TEXT);
        CREATE TABLE parking_sessions (
          session_id INTEGER PRIMARY KEY, user_id INTEGER, city TEXT,
          started_at TEXT, duration_min INTEGER, amount_ils REAL, channel TEXT);
        """
    )
    for uid in range(1, 301):
        cur.execute(
            "INSERT INTO users VALUES (?,?,?)",
            (uid, random.choice(CITIES), "2026-01-01"),
        )
    sid = 1
    start = datetime(2026, 9, 1)
    for uid in range(1, 301):
        for _ in range(random.randint(1, 40)):
            t = start + timedelta(
                days=random.randint(0, 90), hours=random.randint(6, 22)
            )
            dur = random.choice([30, 45, 60, 90, 120, 180, 240])
            cur.execute(
                "INSERT INTO parking_sessions VALUES (?,?,?,?,?,?,?)",
                (
                    sid,
                    uid,
                    random.choice(CITIES),
                    t.isoformat(),
                    dur,
                    round(dur * random.uniform(0.12, 0.25), 2),
                    random.choice(CHANNELS),
                ),
            )
            sid += 1
    con.commit()
    return con


if __name__ == "__main__":
    con = build_connection("parking.db")
    n = con.execute("SELECT COUNT(*) FROM parking_sessions").fetchone()[0]
    print(f"parking.db written with {n} sessions")
