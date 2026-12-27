/* =========================================================
   OLA Ride Insights - Step 5 (part 3)
   Extra business insights, including a JOIN
   Run 01_create_and_load.sql first.
   ========================================================= */

USE ola_db;

-- ---------------------------------------------------------
-- A small lookup table so we can practise a JOIN:
-- which category each vehicle belongs to
-- ---------------------------------------------------------
DROP TABLE IF EXISTS vehicle_category;

CREATE TABLE vehicle_category (
    Vehicle_Type VARCHAR(20) PRIMARY KEY,
    Category     VARCHAR(20)
);

INSERT INTO vehicle_category (Vehicle_Type, Category) VALUES
    ('Bike',        'Two-wheeler'),
    ('eBike',       'Two-wheeler'),
    ('Auto',        'Three-wheeler'),
    ('Mini',        'Car'),
    ('Prime Sedan', 'Car'),
    ('Prime Plus',  'Car'),
    ('Prime SUV',   'Car');


-- ---------------------------------------------------------
-- E1. Bookings, success rate and revenue by vehicle category (JOIN)
-- ---------------------------------------------------------
SELECT vc.Category,
       COUNT(*)                                                    AS bookings,
       ROUND(100 * SUM(r.Booking_Status = 'Success') / COUNT(*), 1) AS success_rate_pct,
       SUM(r.Revenue)                                              AS revenue
FROM rides AS r
JOIN vehicle_category AS vc
     ON r.Vehicle_Type = vc.Vehicle_Type
GROUP BY vc.Category
ORDER BY revenue DESC;


-- ---------------------------------------------------------
-- E2. Money earned vs money lost by booking status
-- ---------------------------------------------------------
SELECT Booking_Status,
       COUNT(*)           AS bookings,
       SUM(Booking_Value) AS booking_value,
       ROUND(100 * SUM(Booking_Value) / (SELECT SUM(Booking_Value) FROM rides), 1) AS share_pct
FROM rides
GROUP BY Booking_Status
ORDER BY booking_value DESC;


-- ---------------------------------------------------------
-- E3. How many "customer" cancellations were really caused by the driver?
-- ---------------------------------------------------------
SELECT CASE
           WHEN Canceled_Rides_by_Customer IN ('Driver is not moving towards pickup location',
                                               'Driver asked to cancel')
           THEN 'Caused by driver'
           ELSE 'Customer reason'
       END      AS cause,
       COUNT(*) AS canceled_by_customer
FROM rides
WHERE Booking_Status = 'Canceled by Customer'
GROUP BY cause;


-- ---------------------------------------------------------
-- E4. Revenue and share by payment method (successful rides)
-- ---------------------------------------------------------
SELECT Payment_Method,
       COUNT(*)     AS rides,
       SUM(Revenue) AS revenue,
       ROUND(100 * SUM(Revenue) / (SELECT SUM(Revenue) FROM rides), 1) AS revenue_share_pct
FROM rides
WHERE Booking_Status = 'Success'
GROUP BY Payment_Method
ORDER BY revenue DESC;


-- ---------------------------------------------------------
-- E5. Bookings and success rate by hour of the day (peak hours)
-- ---------------------------------------------------------
SELECT Booking_Hour,
       COUNT(*)                                                 AS bookings,
       ROUND(100 * SUM(Booking_Status = 'Success') / COUNT(*), 1) AS success_rate_pct
FROM rides
GROUP BY Booking_Hour
ORDER BY bookings DESC
LIMIT 5;


-- ---------------------------------------------------------
-- E6. Top 5 customers by total value of successful rides
-- ---------------------------------------------------------
SELECT Customer_ID,
       COUNT(*)     AS successful_rides,
       SUM(Revenue) AS total_revenue
FROM rides
WHERE Booking_Status = 'Success'
GROUP BY Customer_ID
ORDER BY total_revenue DESC
LIMIT 5;
