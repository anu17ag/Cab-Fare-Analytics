
import os, sqlite3
import pandas as pd

DB_PATH = os.path.join("data","processed","cab_fare.db")
CSV = os.path.join("data","processed","clean_trips.csv")
SCHEMA = os.path.join("sql","schema_sqlite.sql")

def main():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    with open(SCHEMA,"r") as f:
        cur.executescript(f.read())
    df = pd.read_csv(CSV, parse_dates=["pickup_datetime","dropoff_datetime"])
    df.to_sql("trips", conn, if_exists="append", index=False)
    conn.commit(); conn.close()
    print(f"Loaded {len(df)} rows into {DB_PATH}")

if __name__ == "__main__":
    main()

