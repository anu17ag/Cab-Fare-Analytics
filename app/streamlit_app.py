
import os
import pandas as pd
import streamlit as st
import pydeck as pdk
import plotly.express as px

st.set_page_config(page_title="Cab Fare Analytics", layout="wide")

@st.cache_data
def load_data():
    path = os.path.join("data","processed","clean_trips.csv")
    if not os.path.exists(path):
        st.error("Run: python src/etl/clean_trips.py first.")
        st.stop()
    df = pd.read_csv(path, parse_dates=["pickup_datetime","dropoff_datetime"])
    return df

df = load_data()

st.title("🚖 Cab Fare Analytics Platform")
st.caption("Filter trips, explore fares, and visualize demand patterns.")

with st.sidebar:
    st.header("Filters")
    date_min = df["pickup_datetime"].min().date()
    date_max = df["pickup_datetime"].max().date()
    date_range = st.date_input("Date range", value=(date_min, date_max))
    locations = sorted(list(set(df["pickup_location"].unique()) | set(df["dropoff_location"].unique())))
    pick_loc = st.multiselect("Pickup location", locations, default=[])
    pay_types = st.multiselect("Payment type", sorted(df["payment_type"].unique().tolist()), default=[])
    min_dist, max_dist = st.slider("Distance (km)", float(df["distance_km"].min()), float(df["distance_km"].max()), (float(df["distance_km"].min()), float(df["distance_km"].max())))

mask = (df["pickup_datetime"].dt.date >= date_range[0]) & (df["pickup_datetime"].dt.date <= date_range[1])
if pick_loc:
    mask &= df["pickup_location"].isin(pick_loc)
if pay_types:
    mask &= df["payment_type"].isin(pay_types)
mask &= (df["distance_km"] >= min_dist) & (df["distance_km"] <= max_dist)

fdf = df[mask].copy()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Trips", len(fdf))
c2.metric("Avg Fare (₹)", f"{fdf['fare_amount'].mean():.2f}" if len(fdf) else "0.00")
c3.metric("Avg Distance (km)", f"{fdf['distance_km'].mean():.2f}" if len(fdf) else "0.00")
c4.metric("Avg Duration (min)", f"{fdf['trip_duration_min'].mean():.1f}" if len(fdf) else "0.0")

tab1, tab2, tab3, tab4 = st.tabs(["Trends", "Locations Map", "Distributions", "Payment & Fuel"])

with tab1:
    if len(fdf):
        ts = fdf.groupby(fdf["pickup_datetime"].dt.date).agg(trips=("trip_id","count"), avg_fare=("fare_amount","mean")).reset_index().rename(columns={"pickup_datetime":"date"})
        fig1 = px.line(ts, x="pickup_datetime", y="trips", title="Trips Over Time")
        fig2 = px.line(ts, x="pickup_datetime", y="avg_fare", title="Average Fare Over Time")
        st.plotly_chart(fig1, use_container_width=True)
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("No data for selected filters.")

with tab2:
    if len(fdf):
        pickup_points = fdf[["pickup_lat","pickup_lng"]].rename(columns={"pickup_lat":"lat","pickup_lng":"lon"})
        st.pydeck_chart(pdk.Deck(
            map_style=None,
            initial_view_state=pdk.ViewState(latitude=12.97, longitude=77.59, zoom=10, pitch=40),
            layers=[pdk.Layer("HexagonLayer", data=pickup_points, get_position='[lon, lat]', radius=300, elevation_scale=4, elevation_range=[0,1000], pickable=True, extruded=True)]
        ))
    else:
        st.info("No data to map.")

with tab3:
    if len(fdf):
        fig = px.histogram(fdf, x="fare_amount", nbins=40, title="Fare Distribution")
        st.plotly_chart(fig, use_container_width=True)
        hourly = fdf.groupby("hour").size().reset_index(name="trips")
        figh = px.bar(hourly, x="hour", y="trips", title="Trips by Hour")
        st.plotly_chart(figh, use_container_width=True)
    else:
        st.info("No data to visualize.")

with tab4:
    if len(fdf):
        pay = fdf.groupby("payment_type").size().reset_index(name="trips")
        figp = px.pie(pay, names="payment_type", values="trips", title="Payment Type Split")
        st.plotly_chart(figp, use_container_width=True)
        sc = fdf.groupby(fdf["pickup_datetime"].dt.date).agg(avg_fare=("fare_amount","mean"), fuel=("fuel_price","mean")).reset_index()
        figsc = px.scatter(sc, x="fuel", y="avg_fare", trendline="ols", title="Fuel Price vs Avg Fare (Daily)")
        st.plotly_chart(figsc, use_container_width=True)
    else:
        st.info("No data to visualize.")

st.markdown("---")
st.caption("Update scrapers in src/scrape/ to pull real external data. Then re-run ETL.")

