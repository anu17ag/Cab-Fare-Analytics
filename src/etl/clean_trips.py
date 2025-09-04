
import os
import pandas as pd
import numpy as np
from src.scrape.scrape_fuel_prices import scrape_fuel_prices
from src.scrape.scrape_weather import scrape_weather

RAW_XLSX = os.path.join("data", "raw", "trips_sample.xlsx")
OUT_CSV = os.path.join("data", "processed", "clean_trips.csv")
PBI_CSV = os.path.join("data", "powerbi", "dataset_for_power_bi.csv")

def main():
    df = pd.read_excel(RAW_XLSX, engine="openpyxl")
    df["pickup_datetime"] = pd.to_datetime(df["pickup_datetime"])
    df["dropoff_datetime"] = pd.to_datetime(df["dropoff_datetime"])

    # cap extreme distance outliers (99th percentile)
    q99 = df["distance_km"].quantile(0.99)
    df.loc[df["distance_km"] > q99, "distance_km"] = q99

    # Impute missing fares with median fare/km
    fpk = (df["fare_amount"] / df["distance_km"].replace(0, np.nan)).median(skipna=True)
    df["fare_amount"] = df["fare_amount"].fillna(30 + df["distance_km"] * fpk).round(2)

    # Features
    df["trip_duration_min"] = (df["dropoff_datetime"] - df["pickup_datetime"]).dt.total_seconds() / 60.0
    df["fare_per_km"] = (df["fare_amount"] / df["distance_km"].replace(0, np.nan)).fillna(0).round(2)
    df["hour"] = df["pickup_datetime"].dt.hour
    df["weekday"] = df["pickup_datetime"].dt.weekday

    # External enrichment
    fuel = scrape_fuel_prices()
    weather = scrape_weather()
    fuel["date"] = pd.to_datetime(fuel["date"]).dt.date
    weather["date"] = pd.to_datetime(weather["date"]).dt.date

    df["date"] = df["pickup_datetime"].dt.date
    df = df.merge(fuel[["date","fuel_price_per_litre"]], on="date", how="left")
    df = df.merge(weather[["date","avg_temp_c","rain"]], on="date", how="left")
    df = df.rename(columns={"fuel_price_per_litre":"fuel_price"})
    df["rain"] = df["rain"].astype(int)

    # Save
    df.to_csv(OUT_CSV, index=False)
    df.to_csv(PBI_CSV, index=False)
    print(f"Wrote {OUT_CSV} and {PBI_CSV} - {len(df)} rows.")

if __name__ == "__main__":
    main()

