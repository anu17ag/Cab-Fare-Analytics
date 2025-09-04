-- Average fare by weekday
SELECT weekday, ROUND(AVG(fare_amount),2) AS avg_fare
FROM trips
GROUP BY weekday
ORDER BY weekday;

-- Peak demand hours
SELECT hour, COUNT(*) AS trips
FROM trips
GROUP BY hour
ORDER BY trips DESC
LIMIT 10;

-- Top pickup locations
SELECT pickup_location, COUNT(*) AS trips
FROM trips
GROUP BY pickup_location
ORDER BY trips DESC
LIMIT 10;

-- Fuel price vs avg fare (daily)
SELECT DATE(pickup_datetime) AS d, ROUND(AVG(fare_amount),2) AS avg_fare, ROUND(AVG(fuel_price),2) AS avg_fuel
FROM trips
GROUP BY d
ORDER BY d;

-- Payment method split
SELECT payment_type, COUNT(*) AS trips, ROUND(AVG(fare_amount),2) AS avg_fare
FROM trips
GROUP BY payment_type
ORDER BY trips DESC;
