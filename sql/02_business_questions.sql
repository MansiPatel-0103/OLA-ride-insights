/* =========================================================
   OLA Ride Insights - Step 5 (part 2)
   The 10 SQL questions from the project brief
   Run 01_create_and_load.sql first.
   ========================================================= */

USE ola_db;

-- ---------------------------------------------------------
-- Q1. Retrieve all successful bookings
--     (63,967 rows - Workbench shows the first 1,000)
-- ---------------------------------------------------------
SELECT *
FROM rides
WHERE Booking_Status = 'Success';

-- How many?
SELECT COUNT(*) AS successful_bookings
FROM rides
WHERE Booking_Status = 'Success';


-- ---------------------------------------------------------
-- Q2. Find the average ride distance for each vehicle type
--     Successful rides only: cancelled bookings have 0 km,
--     which would pull the average down (the "distance trap").
-- ---------------------------------------------------------
SELECT Vehicle_Type,
       ROUND(AVG(Ride_Distance), 2) AS avg_distance_km
FROM rides
WHERE Booking_Status = 'Success'
GROUP BY Vehicle_Type
ORDER BY avg_distance_km DESC;


-- ---------------------------------------------------------
-- Q3. Get the total number of cancelled rides by customers
-- ---------------------------------------------------------
SELECT COUNT(*) AS canceled_by_customer
FROM rides
WHERE Booking_Status = 'Canceled by Customer';


-- ---------------------------------------------------------
-- Q4. List the top 5 customers who booked the highest number of rides
--     Note: only one customer has 5 bookings and 26 are tied at 4,
--     so places 2-5 are ties (broken here by Customer_ID).
-- ---------------------------------------------------------
SELECT Customer_ID,
       COUNT(*) AS total_bookings
FROM rides
GROUP BY Customer_ID
ORDER BY total_bookings DESC, Customer_ID
LIMIT 5;

-- How many customers share each booking count? (shows the ties)
SELECT total_bookings,
       COUNT(*) AS customers
FROM (SELECT Customer_ID, COUNT(*) AS total_bookings
      FROM rides
      GROUP BY Customer_ID) AS per_customer
GROUP BY total_bookings
ORDER BY total_bookings DESC;


-- ---------------------------------------------------------
-- Q5. Get the number of rides cancelled by drivers due to
--     personal and car-related issues
-- ---------------------------------------------------------
SELECT COUNT(*) AS personal_and_car_issues
FROM rides
WHERE Canceled_Rides_by_Driver = 'Personal & Car related issue';


-- ---------------------------------------------------------
-- Q6. Find the maximum and minimum driver ratings for Prime Sedan bookings
--     (NULL ratings from cancelled bookings are ignored automatically)
-- ---------------------------------------------------------
SELECT MAX(Driver_Ratings) AS max_driver_rating,
       MIN(Driver_Ratings) AS min_driver_rating
FROM rides
WHERE Vehicle_Type = 'Prime Sedan';


-- ---------------------------------------------------------
-- Q7. Retrieve all rides where payment was made using UPI
--     (25,881 rows - Workbench shows the first 1,000)
-- ---------------------------------------------------------
SELECT *
FROM rides
WHERE Payment_Method = 'UPI';

-- How many?
SELECT COUNT(*) AS upi_rides
FROM rides
WHERE Payment_Method = 'UPI';


-- ---------------------------------------------------------
-- Q8. Find the average customer rating per vehicle type
-- ---------------------------------------------------------
SELECT Vehicle_Type,
       ROUND(AVG(Customer_Rating), 2) AS avg_customer_rating
FROM rides
GROUP BY Vehicle_Type
ORDER BY avg_customer_rating DESC;


-- ---------------------------------------------------------
-- Q9. Calculate the total booking value of rides completed successfully
--     Successful rides only: cancelled bookings still show a fare,
--     but no money was paid (the "money trap").
-- ---------------------------------------------------------
SELECT SUM(Booking_Value) AS total_successful_booking_value
FROM rides
WHERE Booking_Status = 'Success';


-- ---------------------------------------------------------
-- Q10. List all incomplete rides along with the reason
--      (3,926 rides - all of them have Booking_Status = 'Success')
-- ---------------------------------------------------------
SELECT Booking_ID,
       Booking_Date,
       Vehicle_Type,
       Incomplete_Rides_Reason
FROM rides
WHERE Incomplete_Rides = 'Yes';

-- Summary by reason
SELECT Incomplete_Rides_Reason,
       COUNT(*) AS incomplete_rides
FROM rides
WHERE Incomplete_Rides = 'Yes'
GROUP BY Incomplete_Rides_Reason
ORDER BY incomplete_rides DESC;
