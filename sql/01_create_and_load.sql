/* =========================================================
   OLA Ride Insights - Step 5 (part 1)
   Create the database and table, then load the clean data
   Tool: MySQL Workbench (MySQL 8.0)
   ========================================================= */

-- 1. Create the database and use it
CREATE DATABASE IF NOT EXISTS ola_db;
USE ola_db;

-- 2. Create the table (one row = one booking)
--    Date, Time and Hour are renamed to Booking_Date, Booking_Time and Booking_Hour
--    because DATE, TIME and HOUR are SQL keywords.
DROP TABLE IF EXISTS rides;

CREATE TABLE rides (
    Booking_Date               DATE,
    Booking_Time               TIME,
    Booking_ID                 VARCHAR(20) PRIMARY KEY,
    Booking_Status             VARCHAR(30),
    Customer_ID                VARCHAR(15),
    Vehicle_Type               VARCHAR(20),
    Pickup_Location            VARCHAR(50),
    Drop_Location              VARCHAR(50),
    V_TAT                      INT NULL,           -- vehicle arrival time (empty for non-successful bookings)
    C_TAT                      INT NULL,           -- customer boarding time (empty for non-successful bookings)
    Canceled_Rides_by_Customer VARCHAR(100),
    Canceled_Rides_by_Driver   VARCHAR(100),
    Incomplete_Rides           VARCHAR(20),
    Incomplete_Rides_Reason    VARCHAR(50),
    Booking_Value              INT,
    Payment_Method             VARCHAR(20),
    Ride_Distance              INT,
    Driver_Ratings             DECIMAL(2,1) NULL,  -- empty for non-successful bookings
    Customer_Rating            DECIMAL(2,1) NULL,  -- empty for non-successful bookings
    Booking_Hour               TINYINT,
    Day_Name                   VARCHAR(10),
    Revenue                    INT                 -- Booking_Value for Success rides, 0 for the rest
);

-- 3. Load the clean CSV made in Step 3
--    Needs local_infile turned on (see README > How to run > SQL).
--    Change the path below to where the project is on your computer.
--    Empty number boxes are loaded as NULL (not 0) so averages stay correct.
LOAD DATA LOCAL INFILE 'C:/Users/mansi/OneDrive/Documents/GitHub/OLA-ride-insights/data/processed/ola_clean.csv'
INTO TABLE rides
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 LINES
(Booking_Date, Booking_Time, Booking_ID, Booking_Status, Customer_ID, Vehicle_Type,
 Pickup_Location, Drop_Location, @v_tat, @c_tat, Canceled_Rides_by_Customer,
 Canceled_Rides_by_Driver, Incomplete_Rides, Incomplete_Rides_Reason, Booking_Value,
 Payment_Method, Ride_Distance, @driver_rating, @customer_rating, Booking_Hour, Day_Name, Revenue)
SET V_TAT           = ROUND(NULLIF(@v_tat, '')),
    C_TAT           = ROUND(NULLIF(@c_tat, '')),
    Driver_Ratings  = NULLIF(@driver_rating, ''),
    Customer_Rating = NULLIF(@customer_rating, '');

-- 4. Check the load (expected: 103024 rows, revenue 35080467)
SELECT COUNT(*)     AS total_rows,
       SUM(Revenue) AS total_revenue
FROM rides;

SELECT Booking_Status, COUNT(*) AS bookings
FROM rides
GROUP BY Booking_Status
ORDER BY bookings DESC;
