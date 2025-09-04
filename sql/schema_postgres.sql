DROP TABLE IF EXISTS trips;
CREATE TABLE trips (
  trip_id TEXT PRIMARY KEY,
  pickup_datetime TIMESTAMP,
  dropoff_datetime TIMESTAMP,
  pickup_location TEXT,
  pickup_lat DOUBLE PRECISION,
  pickup_lng DOUBLE PRECISION,
  dropoff_location TEXT,
  dropoff_lat DOUBLE PRECISION,
  dropoff_lng DOUBLE PRECISION,
  distance_km DOUBLE PRECISION,
  fare_amount DOUBLE PRECISION,
  passenger_count INT,
  payment_type TEXT,
  trip_duration_min DOUBLE PRECISION,
  fare_per_km DOUBLE PRECISION,
  hour INT,
  weekday INT,
  fuel_price DOUBLE PRECISION,
  avg_temp_c DOUBLE PRECISION,
  rain INT
);
