
import os
import pandas as pd

def scrape_weather():
    """
    Example weather scraper with CSV fallback.
    Replace with Open-Meteo or IMD API (ensure compliance), otherwise uses fallback CSV.
    """
    fallback = os.path.join(os.path.dirname(__file__), "../../data/external/weather_sample.csv")
    try:
        # Placeholder to demonstrate structure
        raise RuntimeError("Scraper not configured. Using fallback.")
    except Exception:
        return pd.read_csv(fallback, parse_dates=["date"])

if __name__ == "__main__":
    df = scrape_weather()
    print(df.head())

