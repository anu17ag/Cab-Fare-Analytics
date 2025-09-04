
import pandas as pd
df = pd.read_csv("data/processed/clean_trips.csv", parse_dates=["pickup_datetime","dropoff_datetime"])
print("Rows:", len(df))
print("Columns:", list(df.columns))
print(df.head())
print(df["fare_amount"].describe())
print(df["payment_type"].value_counts())

