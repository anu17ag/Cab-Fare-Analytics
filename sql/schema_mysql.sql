DROP TABLE IF EXISTS trips;
CREATE TABLE trips (
  trip_id VARCHAR(20) PRIMARY KEY,
  pickup_datetime DATETIME,
  dropoff_datetime DATETIME,
  pickup_location VARCHAR(100),
  pickup_lat DOUBLE,
  pickup_lng DOUBLE,
  dropoff_location VARCHAR(100),
  dropoff_lat DOUBLE,
  dropoff_lng DOUBLE,
  distance_km DOUBLE,
  fare_amount DOUBLE,
  passenger_count INT,
  payment_type VARCHAR(20),
  trip_duration_min DOUBLE,
  fare_per_km DOUBLE,
  hour INT,
  weekday INT,
  fuel_price DOUBLE,
  avg_temp_c DOUBLE,
  rain TINYINT
);
