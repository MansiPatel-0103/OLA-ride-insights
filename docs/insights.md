# Insights & Recommendations – OLA Ride Insights

**Data:** 1,03,024 OLA bookings in Bangalore, 1–31 July 2024 (`data/processed/ola_clean.csv`).
**Sources:** Python EDA (`scripts/step4_eda.py`), MySQL queries (`sql/`), Power BI dashboard (`powerbi/OLA_Dashboard.pbix`). All numbers below match across the three tools.

## 1. Executive summary

| Metric | Value |
|---|---|
| Total bookings | 1,03,024 |
| Successful rides | 63,967 (**62.1%**) |
| Failed bookings | 39,057 (37.9%) |
| Revenue (successful rides) | **₹3.51 crore** |
| Fares lost to failed bookings | **₹2.15 crore** |
| Average fare / median fare | ₹548 / ₹385 |
| Average ride distance (successful rides) | 22.9 km |
| Average driver rating / customer rating | 4.00 / 4.00 (all ratings are between 3 and 5) |

**The main story:** more than one in three bookings never became a ride, and **88% of those failures trace back to the driver side** – drivers cancelling, no driver being found, or drivers causing the customer to cancel. Fixing driver reliability is the biggest lever for both revenue and customer experience.

## 2. Where OLA loses rides

| Failure type | Bookings | Share of all bookings | Fares lost |
|---|---|---|---|
| Canceled by Driver | 18,434 | 17.9% | ₹1.02 Cr |
| Canceled by Customer | 10,499 | 10.2% | ₹0.58 Cr |
| Driver Not Found | 10,124 | 9.8% | ₹0.55 Cr |
| **Total** | **39,057** | **37.9%** | **₹2.15 Cr** |

- **Hidden driver problem:** 5,845 of the 10,499 customer cancellations (**56%**) were caused by the driver – "Driver is not moving towards pickup location" (3,175) and "Driver asked to cancel" (2,670).
- Adding these to driver cancellations and "Driver Not Found" gives **34,403 driver-related failures = 88% of all failed bookings**, worth about **₹1.89 crore** in fares.
- **Top driver reasons:** Personal & car related issue (35%), Customer related issue (29%), Customer was coughing/sick (20%), More than permitted people (15%).
- **Vehicle condition** shows up three times: drivers' "car related issue", customers cancelling because "AC is not working" (1,568) and 1,591 rides stopped by "Vehicle breakdown".
- The failure rate is almost the same everywhere: success rate stays between 60.4% and 63.6% for every hour, between 61.4% and 63.0% for every vehicle type, and between 59.8% and 64.0% for every pickup area. **The problem is system-wide, not tied to one time, place or vehicle.**

## 3. Answers to the four business questions in the brief

### 3.1 Peak demand hours and driver allocation
- Demand is **almost flat**: every hour has 4,176–4,408 bookings. The busiest hours are 12:00, 15:00 and 08:00, but the busiest hour is only 5.6% above the quietest (18:00).
- Every day of July had 3,072–3,432 bookings. Monday–Wednesday only *look* busier in totals because July 2024 had five of each; per day they are the same as other days.
- **Implication:** there is no strong peak to staff for. Driver supply should be **steady across the day**, and effort should go into making the drivers who are on the road accept and complete rides.

### 3.2 Customer behaviour for marketing
- 94,544 different customers; **91.6% booked only once** in July and the most loyal customer booked 5 times.
- **Cash (55%) and UPI (40%)** bring in 95% of revenue; cards bring in only 5%.
- Demand is split evenly across all 7 vehicle types (about 14% each).
- **Implication:** the opportunity is **retention** – turning one-time riders into repeat riders – and nudging cash users towards UPI.

### 3.3 Pricing patterns and surge pricing
- 70% of fares are ₹500 or less; 21% are ₹500–₹1,000; only 9% are above ₹1,000.
- Average fare is nearly the same for every vehicle (₹541–₹557).
- **Fare does not rise with distance** (correlation 0.002) – unusual for a ride-hailing business.
- **Limitation:** the data has no surge flag or fare breakdown, so surge pricing effectiveness **cannot be measured** from this dataset.

### 3.4 Anomalies and possible fraud
- Fare is unrelated to distance (see above) – worth checking how fares are recorded.
- **2,121 bookings** have the same pickup and drop area.
- **3,926 "Success" bookings** were actually incomplete (stopped halfway) but still carry a full fare and payment.
- No rating is below 3 stars, which is unusual for real app ratings.
- Bookings are spread unusually evenly across hours, days, vehicles and areas, which suggests this is **practice (synthetic) data**. Findings are presented with that caveat.

## 4. Recommendations

| # | Recommendation | Why (from the data) |
|---|---|---|
| 1 | **Driver reliability programme** – track each driver's acceptance and cancellation rate, reward completion, and penalise repeated cancellations | 88% of failed bookings are driver-related |
| 2 | **Auto-reassign when a driver is not moving** – if GPS shows the driver is not heading to the pickup within a few minutes, reassign the ride before the customer cancels | 3,175 customer cancels: "driver not moving towards pickup" |
| 3 | **Vehicle maintenance support** – partner garages, AC checks, breakdown cover for drivers | Car issues are the #1 driver reason; 1,568 "AC not working" cancels; 1,591 breakdowns |
| 4 | **Improve matching to cut "Driver Not Found"** – widen search radius or offer small incentives in under-served areas | 10,124 bookings (9.8%) found no driver |
| 5 | **Push UPI / digital payments** – small cashback for UPI | 55% of revenue is still cash |
| 6 | **Retention offers for first-time riders** – e.g. a discount on the second ride | 91.6% of customers booked only once |
| 7 | **Improve data capture** – record surge multiplier, fare breakdown, partial fares for incomplete rides and the full 1–5 rating scale | Needed to analyse pricing and incomplete rides properly |

**Size of the prize:** if driver-related failures were cut by a quarter, about 8,600 more bookings would become rides – roughly **₹47 lakh** more revenue a month at the current average fare.

## 5. Assumptions and limitations
- Revenue counts **successful rides only**. Booking_Value on failed bookings is the fare shown, not money earned.
- Incomplete rides (3,926) are counted at full fare because a payment is recorded for each; excluding them would give ₹3.28 crore.
- Average distance uses successful rides only (failed bookings have 0 km).
- V_TAT and C_TAT are assumed to be in seconds (units not stated).
- The dataset appears to be synthetic practice data, so patterns are flatter than real-world data would be.
