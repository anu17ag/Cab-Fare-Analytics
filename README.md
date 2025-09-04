# Cab Fare Analytics Platform

End-to-end data analyst portfolio project using **Excel, Python (scraping + cleaning), SQL, Power BI, and Streamlit**.

## 🚀 Features
- Synthetic cab trips dataset (Excel) + external data (fuel prices, weather)
- ETL: Clean with pandas, enrich with external data
- SQL: Load to SQLite (easy), with scripts for MySQL/Postgres
- Analytics: Ready-made SQL queries
- Power BI: `data/powerbi/dataset_for_power_bi.csv` to build dashboards
- Streamlit app: Interactive filters, charts, and maps

## 🧰 Tech
Excel · Python · Pandas · Requests/BS4 · SQLAlchemy · SQLite/MySQL/Postgres · Power BI · Streamlit

---

## 1) Setup

```bash
pip install -r requirements.txt
```

Optional: Create a `.env` for MySQL/Postgres:
```
POSTGRES_URL=postgresql+psycopg2://user:password@localhost:5432/cabdb
MYSQL_URL=mysql+mysqldb://user:password@localhost:3306/cabdb
```

## 2) Generate/Clean/Load Data
```bash
# Clean & enrich Excel -> CSV
python src/etl/clean_trips.py

# Load to SQLite
python src/etl/load_to_sqlite.py

# Or load to Postgres/MySQL (requires DB & creds)
python src/etl/load_to_postgres.py
python src/etl/load_to_mysql.py
```

## 3) Run Streamlit
```bash
streamlit run app/streamlit_app.py
```

## 4) Power BI
- Open Power BI Desktop and import `data/powerbi/dataset_for_power_bi.csv`
- Suggested visuals: KPI cards (Avg Fare, Avg Distance), Hourly/Weekday heatmap, Map of pickup/dropoff, Payment type split.

## Structure
```
cab-fare-analytics-platform/
├─ app/streamlit_app.py
├─ data/{raw,external,processed,powerbi}
├─ sql/{schema_*.sql,queries.sql}
├─ src/scrape/*.py
├─ src/etl/*.py
├─ src/eda/quick_eda.py
└─ requirements.txt
```
