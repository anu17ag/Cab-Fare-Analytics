DROP TABLE IF EXISTS trips;
CREATE TABLE trips (
  trip_id TEXT PRIMARY KEY,
  pickup_datetime TEXT,
  dropoff_datetime TEXT,
  pickup_location TEXT,
  pickup_lat REAL,
  pickup_lng REAL,
  dropoff_location TEXT,
  dropoff_lat REAL,
  dropoff_lng REAL,
  distance_km REAL,
  fare_amount REAL,
  passenger_count INTEGER,
  payment_type TEXT,
  trip_duration_min REAL,
  fare_per_km REAL,
  hour INTEGER,
  weekday INTEGER,
  fuel_price REAL,
  avg_temp_c REAL,
  rain INTEGER
);
