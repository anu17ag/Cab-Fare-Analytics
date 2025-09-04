
import os
import pandas as pd
from sqlalchemy import create_engine, text

CSV = os.path.join("data","processed","clean_trips.csv")
SCHEMA = os.path.join("sql","schema_postgres.sql")
DB_URL = os.getenv("POSTGRES_URL","postgresql+psycopg2://user:password@localhost:5432/cabdb")

def main():
    engine = create_engine(DB_URL)
    with engine.begin() as con:
        con.execute(text(open(SCHEMA).read()))
        df = pd.read_csv(CSV, parse_dates=["pickup_datetime","dropoff_datetime"])
        df.to_sql("trips", con, if_exists="append", index=False)
    print("Loaded data to Postgres.")

if __name__ == "__main__":
    main()

