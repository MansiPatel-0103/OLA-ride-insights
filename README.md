# OLA Ride Insights 🚕

End-to-end data analytics project on **1,03,024 OLA ride bookings** in Bangalore (July 2024): data cleaning and exploratory analysis in **Python**, business questions in **MySQL**, and an interactive **Power BI** dashboard – ending with clear business recommendations.

![Power BI dashboard – Overall page](images/dashboard/1_overall.png)

## Key results

| | |
|---|---|
| Bookings | **1,03,024** |
| Success rate | **62.1%** (63,967 completed rides) |
| Revenue (completed rides) | **₹3.51 crore** |
| Fares lost to failed bookings | **₹2.15 crore** |
| Failed bookings caused by the driver side | **88%** |

**Headline insight:** more than one in three bookings never became a ride. Driver cancellations (17.9%), "driver not found" (9.8%) and customer cancellations caused by the driver (56% of all customer cancels) together explain 88% of failures. Improving driver reliability is OLA's biggest opportunity.
➡️ Full write-up: [docs/insights.md](docs/insights.md)

## Business problem

OLA collects large amounts of ride data but needs actionable insights to improve operations, customer satisfaction and strategy. The brief asked for:
- **Peak demand** hours and driver allocation
- **Customer behaviour** for marketing
- **Pricing patterns** and surge pricing
- **Anomalies or fraud** in ride data

## Tools

| Tool | Used for |
|---|---|
| Python – pandas | Exploring and cleaning the data |
| Python – Matplotlib, Seaborn | 11 exploratory charts |
| MySQL 8.0 (Workbench) | Database, 10 business questions, extra insights with a JOIN |
| Power BI Desktop | 5-page interactive dashboard with KPI cards, slicers and 21 DAX measures |
| Git & GitHub | Version control – one commit per project step |

## Project steps

| Step | What was done | Files |
|---|---|---|
| 1. Setup | Repository, folder structure, `.gitignore` | – |
| 2. Understand the data | First look at rows, columns and booking statuses | [`scripts/step2_explore.py`](scripts/step2_explore.py) |
| 3. Clean the data | Health check (empty boxes, duplicates, types); filled empty text with "Not Applicable", kept empty ratings as blanks, added `Hour`, `Day_Name` and `Revenue` | [`step3_check_problems.py`](scripts/step3_check_problems.py), [`step3_clean_data.py`](scripts/step3_clean_data.py), [`data_dictionary.md`](docs/data_dictionary.md) |
| 4. EDA | 11 charts with pandas, Matplotlib and Seaborn | [`scripts/step4_eda.py`](scripts/step4_eda.py), [`images/eda/`](images/eda) |
| 5. SQL | Loaded the clean data into MySQL, answered the 10 brief questions and extra insights | [`sql/`](sql), [`docs/sql_results.md`](docs/sql_results.md) |
| 6. Power BI | Dashboard pages: Overall, Vehicle Type, Revenue, Cancellation, Ratings | [`powerbi/OLA_Dashboard.pbix`](powerbi), [`images/dashboard/`](images/dashboard) |
| 7. Insights | Answers to the 4 business questions and recommendations | [`docs/insights.md`](docs/insights.md) |

## Dashboard

| Vehicle Type | Revenue |
|---|---|
| ![Vehicle Type](images/dashboard/2_vehicle_type.png) | ![Revenue](images/dashboard/3_revenue.png) |
| **Cancellation** | **Ratings** |
| ![Cancellation](images/dashboard/4_cancellation.png) | ![Ratings](images/dashboard/5_ratings.png) |

## Selected EDA charts

| | |
|---|---|
| ![Cancellation reasons](images/eda/05_cancellation_reasons.png) | ![Earned vs lost revenue](images/eda/11_earned_vs_lost_revenue.png) |
| ![Weekday trap](images/eda/04_weekday_trap.png) | ![Revenue by payment](images/eda/06_revenue_by_payment.png) |

## SQL – the 10 questions

| # | Question | Answer |
|---|---|---|
| 1 | All successful bookings | 63,967 rows |
| 2 | Average ride distance per vehicle (successful rides) | ~25 km for all vehicles, Auto 10.0 km |
| 3 | Rides cancelled by customers | 10,499 |
| 4 | Top 5 customers by bookings | CID954071 (5), then four of the 26 customers tied at 4 |
| 5 | Driver cancellations – personal & car issues | 6,542 |
| 6 | Max / min driver rating for Prime Sedan | 5.0 / 3.0 |
| 7 | Rides paid by UPI | 25,881 rows |
| 8 | Average customer rating per vehicle | 3.99 – 4.01 |
| 9 | Total booking value of successful rides | ₹3,50,80,467 |
| 10 | Incomplete rides with reason | 3,926 (Customer Demand 1,601 · Vehicle Breakdown 1,591 · Other 734) |

Queries: [`sql/02_business_questions.sql`](sql/02_business_questions.sql) · results: [`docs/sql_results.md`](docs/sql_results.md)

## Analyst notes – traps avoided

- **Money trap:** failed bookings still carry a fare. Adding every fare gives ₹5.65 Cr; real revenue (completed rides) is **₹3.51 Cr**. A `Revenue` column fixes this for SQL and Power BI.
- **Distance trap:** failed bookings have 0 km. The average including them is 14.2 km; the real average ride is **22.9 km**.
- **Ratings:** empty ratings were kept empty, not set to 0 – filling with 0 would drop the average from 4.0 to 2.5.
- **Weekday trap:** July 2024 had five Mondays, Tuesdays and Wednesdays, so totals were compared per day.
- **Incomplete rides** (3,926) sit inside "Success"; they are counted at full fare because a payment is recorded (assumption documented).

## Project structure

```
OLA-ride-insights
├── data
│   ├── raw/OLA_DataSet.xlsx          original data (never changed)
│   └── processed/ola_clean.csv       cleaned data used everywhere
├── docs
│   ├── data_dictionary.md            every column explained
│   ├── sql_results.md                answers to the SQL questions
│   └── insights.md                   findings and recommendations
├── images
│   ├── eda/                          11 Python charts
│   ├── sql/                          MySQL Workbench screenshot
│   └── dashboard/                    Power BI page screenshots
├── powerbi
│   ├── OLA_Dashboard.pbix            the dashboard
│   └── OLA_Dashboard.pbip (+ folders) same dashboard as a Power BI Project (readable on GitHub)
├── scripts                           Python scripts for steps 2–4
├── sql                               MySQL scripts
└── requirements.txt
```

## How to run

1. **Python** (3.10+):
   ```
   pip install -r requirements.txt
   python scripts/step3_clean_data.py
   python scripts/step4_eda.py
   ```
2. **MySQL Workbench:** run `SET GLOBAL local_infile = 1;`, add `OPT_LOCAL_INFILE=1` under your connection's *Advanced → Others*, reconnect, change the CSV path in `sql/01_create_and_load.sql`, then run `01`, `02` and `03` in order.
3. **Power BI Desktop:** open `powerbi/OLA_Dashboard.pbix`. If the project is in a different folder, update the CSV path in *Transform data → Data source settings*.

## Scope and limitations

- The project covers Python, SQL and Power BI; the optional Streamlit app from the original brief was left out by choice.
- The dataset has no surge or fare-breakdown columns, so surge pricing could not be measured.
- The data is very evenly spread across hours, days and areas, which suggests practice (synthetic) data.

## Author

**Mansi Patel** – Data / Business Analyst
[LinkedIn](https://www.linkedin.com/in/mansipatel01) · [GitHub](https://github.com/MansiPatel-0103)
