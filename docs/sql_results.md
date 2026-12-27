# SQL Results – OLA Ride Insights (Step 5)

All queries were run in **MySQL Workbench 8.0** on the `ola_db.rides` table (103,024 rows).
Every answer below was also checked against the same calculation in Python (pandas) and matches exactly.

| File | What it does |
|---|---|
| [`sql/01_create_and_load.sql`](../sql/01_create_and_load.sql) | Creates `ola_db`, creates the `rides` table and loads `data/processed/ola_clean.csv` |
| [`sql/02_business_questions.sql`](../sql/02_business_questions.sql) | The 10 SQL questions from the project brief |
| [`sql/03_extra_insights.sql`](../sql/03_extra_insights.sql) | Extra business insights, including a JOIN with a vehicle category table |

## Load check

| total_rows | total_revenue |
|---|---|
| 103,024 | ₹3,50,80,467 |

`LOAD DATA` reported 103,024 records, 0 skipped, 0 warnings. Empty numbers (ratings, V_TAT, C_TAT) were loaded as `NULL`, not 0.

![Load check in MySQL Workbench](../images/sql/workbench_load_check.png)

## The 10 business questions

**Q1. Retrieve all successful bookings** → **63,967 rows** (`WHERE Booking_Status = 'Success'`).

**Q2. Average ride distance for each vehicle type** (successful rides only – cancelled bookings have 0 km and would pull the average down)

| Vehicle_Type | avg_distance_km |
|---|---|
| eBike | 25.15 |
| Prime Plus | 25.03 |
| Prime Sedan | 25.01 |
| Mini | 24.98 |
| Bike | 24.93 |
| Prime SUV | 24.88 |
| Auto | 10.04 |

**Q3. Total number of rides cancelled by customers** → **10,499**

**Q4. Top 5 customers by number of bookings**

| Customer_ID | total_bookings |
|---|---|
| CID954071 | 5 |
| CID189965 | 4 |
| CID199017 | 4 |
| CID201733 | 4 |
| CID263459 | 4 |

Note: only one customer has 5 bookings and **26 customers are tied at 4**, so places 2–5 are ties (broken by Customer_ID). 86,590 of the 94,544 customers booked only once.

**Q5. Rides cancelled by drivers due to personal and car-related issues** → **6,542**

**Q6. Maximum and minimum driver rating for Prime Sedan** → **max 5.0, min 3.0**

**Q7. Rides paid with UPI** → **25,881 rows** (`WHERE Payment_Method = 'UPI'`).

**Q8. Average customer rating per vehicle type**

| Vehicle_Type | avg_customer_rating |
|---|---|
| Prime Plus | 4.01 |
| Prime SUV | 4.00 |
| Prime Sedan | 4.00 |
| Mini | 4.00 |
| Auto | 4.00 |
| Bike | 3.99 |
| eBike | 3.99 |

**Q9. Total booking value of successful rides** → **₹3,50,80,467 (≈ ₹3.51 crore)**. Cancelled bookings still show a fare, but no money was paid, so they are excluded.

**Q10. Incomplete rides with reason** → **3,926 rides** (all have Booking_Status = 'Success')

| Incomplete_Rides_Reason | incomplete_rides |
|---|---|
| Customer Demand | 1,601 |
| Vehicle Breakdown | 1,591 |
| Other Issue | 734 |

## Extra insights (`03_extra_insights.sql`)

**E1. By vehicle category (JOIN with `vehicle_category`)**

| Category | bookings | success_rate_pct | revenue |
|---|---|---|---|
| Car | 58,791 | 62.1 | ₹2,00,01,991 |
| Two-wheeler | 29,478 | 62.1 | ₹1,00,26,630 |
| Three-wheeler | 14,755 | 62.1 | ₹50,51,846 |

**E2. Money earned vs lost by booking status**

| Booking_Status | bookings | booking_value | share_pct |
|---|---|---|---|
| Success | 63,967 | ₹3,50,80,467 | 62.1 |
| Canceled by Driver | 18,434 | ₹1,01,83,427 | 18.0 |
| Canceled by Customer | 10,499 | ₹57,70,901 | 10.2 |
| Driver Not Found | 10,124 | ₹54,99,819 | 9.7 |

Failed bookings carried **₹2.15 crore** of fares that OLA never earned.

**E3. Customer cancellations caused by the driver**

| cause | canceled_by_customer |
|---|---|
| Caused by driver | 5,845 (56%) |
| Customer reason | 4,654 (44%) |

**E4. Revenue by payment method** – Cash ₹1.93 Cr (54.9%), UPI ₹1.42 Cr (40.4%), Credit Card ₹13.1 L (3.7%), Debit Card ₹3.4 L (1.0%).

**E5. Busiest hours** – 12:00 (4,408 bookings), 15:00 (4,376), 08:00 (4,374), 17:00 (4,353), 09:00 (4,347). The busiest hour has only 5.6% more bookings than the quietest (18:00, 4,176), so demand is almost flat across the day.

**E6. Top 5 customers by value of successful rides**

| Customer_ID | successful_rides | total_revenue |
|---|---|---|
| CID836942 | 4 | ₹6,019 |
| CID868113 | 2 | ₹5,986 |
| CID695232 | 2 | ₹5,962 |
| CID176493 | 2 | ₹5,944 |
| CID902403 | 2 | ₹5,938 |
