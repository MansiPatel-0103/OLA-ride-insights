# step4_eda.py
# Step 4: Exploratory Data Analysis (EDA)
# Makes 11 charts from the clean OLA data and saves them in images/eda/
#
# Tools: pandas (tables), matplotlib (drawing), seaborn (nicer charts)
# Run from the project folder:  python scripts/step4_eda.py

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------------------------------------------------
# 0. Settings used by every chart
# ---------------------------------------------------------
BLUE = "#257de0"        # main colour
LIGHT_BLUE = "#84b9f3"  # lighter version of the main colour
ORANGE = "#f47230"      # second colour, used when we compare two groups

sns.set_theme(style="whitegrid")             # clean white background with light grid lines
plt.rcParams["font.size"] = 11
plt.rcParams["axes.spines.top"] = False      # hide the box line at the top
plt.rcParams["axes.spines.right"] = False    # hide the box line on the right
plt.rcParams["axes.titleweight"] = "bold"
plt.rcParams["axes.titlelocation"] = "left"

OUT = "images/eda"
os.makedirs(OUT, exist_ok=True)


def rupees(amount):
    """Write money the Indian way: 35080467 -> Rs 3.51 Cr, 1312793 -> Rs 13.1 L"""
    if amount >= 10000000:
        return f"₹{amount / 10000000:.2f} Cr"
    return f"₹{amount / 100000:.1f} L"


def save(name):
    """Save the current chart as a picture, then put the paper away."""
    plt.tight_layout()
    plt.savefig(f"{OUT}/{name}", dpi=150)
    plt.close()
    print(f"   saved {OUT}/{name}")


# ---------------------------------------------------------
# 1. Open the clean data
# ---------------------------------------------------------
print("Opening the clean OLA data...")
df = pd.read_csv("data/processed/ola_clean.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Successful rides only (used for money, distance and ratings - remember the traps!)
success = df[df["Booking_Status"] == "Success"]

print("All bookings:", len(df))
print("Successful rides:", len(success))
print()

# ---------------------------------------------------------
# CHART 1: Booking status - how many bookings become rides?
# ---------------------------------------------------------
print("CHART 1: Booking status")
status = df["Booking_Status"].value_counts()
share = status / status.sum() * 100
print(status)

plt.figure(figsize=(10, 5))
ax = sns.barplot(x=status.values, y=status.index, color=BLUE, saturation=1)
labels = [f"{count:,}  ({pct:.1f}%)" for count, pct in zip(status.values, share.values)]
ax.bar_label(ax.containers[0], labels=labels, padding=4)
plt.title("Only 62% of bookings became completed rides")
plt.xlabel("Number of bookings")
plt.ylabel("")
plt.xlim(0, status.max() * 1.25)
save("01_booking_status.png")

# ---------------------------------------------------------
# CHART 2: Bookings per day in July
# ---------------------------------------------------------
print("CHART 2: Bookings per day")
per_day = df.groupby("Date").size()
print("Busiest day:", per_day.idxmax().date(), per_day.max())
print("Quietest day:", per_day.idxmin().date(), per_day.min())

plt.figure(figsize=(11, 5))
plt.plot(per_day.index, per_day.values, color=BLUE, linewidth=2, marker="o", markersize=5)
plt.ylim(0, per_day.max() * 1.15)
plt.title("Bookings stayed steady at about 3,300 a day all through July")
plt.xlabel("Date (July 2024)")
plt.ylabel("Number of bookings")
plt.xticks(rotation=45)
save("02_bookings_per_day.png")

# ---------------------------------------------------------
# CHART 3: Bookings per hour - when are the peak hours?
# ---------------------------------------------------------
print("CHART 3: Bookings per hour")
per_hour = df["Hour"].value_counts().sort_index()
print("Busiest hour:", per_hour.idxmax(), per_hour.max())
print("Quietest hour:", per_hour.idxmin(), per_hour.min())

plt.figure(figsize=(11, 5))
sns.barplot(x=per_hour.index, y=per_hour.values, color=BLUE, saturation=1)
plt.title("Bookings are spread evenly across all 24 hours (no strong peak)")
plt.xlabel("Hour of the day (0 = midnight, 12 = noon)")
plt.ylabel("Number of bookings")
save("03_bookings_per_hour.png")

# ---------------------------------------------------------
# CHART 4: The weekday trap
# July 2024 had 5 Mondays, Tuesdays and Wednesdays, but only 4 of the other days.
# So totals make Mon-Wed look busier. The fair comparison is the AVERAGE per day.
# ---------------------------------------------------------
print("CHART 4: Weekday trap")
week_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

total_by_day = df["Day_Name"].value_counts().reindex(week_order)
days_in_july = df.groupby("Date")["Day_Name"].first().value_counts().reindex(week_order)
average_by_day = total_by_day / days_in_july
print(pd.DataFrame({"total": total_by_day, "days in July": days_in_july,
                    "average per day": average_by_day.round(0)}))

short = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
fig, (left, right) = plt.subplots(1, 2, figsize=(13, 5))   # each chart gets its own scale
left.bar(short, total_by_day.values, color=LIGHT_BLUE)
left.set_title("Total bookings (misleading)")
left.set_ylabel("Number of bookings")
right.bar(short, average_by_day.values, color=BLUE)
right.set_title("Average bookings per day (fair)")
right.set_ylabel("Bookings per day")
fig.suptitle("Mon-Wed only look busier because July 2024 had five of each",
             fontweight="bold", x=0.01, ha="left")
save("04_weekday_trap.png")

# ---------------------------------------------------------
# CHART 5: Why do rides get cancelled?
# ---------------------------------------------------------
print("CHART 5: Cancellation reasons")
cust = df.loc[df["Booking_Status"] == "Canceled by Customer", "Canceled_Rides_by_Customer"].value_counts()
drv = df.loc[df["Booking_Status"] == "Canceled by Driver", "Canceled_Rides_by_Driver"].value_counts()
print(cust)
print(drv)

# Two customer reasons are really the driver's fault
driver_fault = ["Driver is not moving towards pickup location", "Driver asked to cancel"]
cust_colours = [ORANGE if reason in driver_fault else BLUE for reason in cust.index]
print("Customer cancellations caused by drivers:", cust[driver_fault].sum(),
      f"({cust[driver_fault].sum() / cust.sum() * 100:.0f}%)")

fig, (top, bottom) = plt.subplots(2, 1, figsize=(11, 8))
top.barh(cust.index, cust.values, color=cust_colours)
top.invert_yaxis()
top.bar_label(top.containers[0], labels=[f"{v:,}" for v in cust.values], padding=4)
top.set_title(f"Cancelled by customer ({cust.sum():,}) - orange = caused by the driver")
top.set_xlim(0, cust.max() * 1.2)

bottom.barh(drv.index, drv.values, color=BLUE)
bottom.invert_yaxis()
bottom.bar_label(bottom.containers[0], labels=[f"{v:,}" for v in drv.values], padding=4)
bottom.set_title(f"Cancelled by driver ({drv.sum():,})")
bottom.set_xlim(0, drv.max() * 1.2)
bottom.set_xlabel("Number of bookings")
save("05_cancellation_reasons.png")

# ---------------------------------------------------------
# CHART 6: Revenue by payment method (successful rides only)
# ---------------------------------------------------------
print("CHART 6: Revenue by payment method")
pay = success.groupby("Payment_Method")["Revenue"].sum().sort_values(ascending=False)
pay_share = pay / pay.sum() * 100
print(pay)

plt.figure(figsize=(10, 5))
ax = sns.barplot(x=pay.index, y=pay.values, color=BLUE, saturation=1)
ax.bar_label(ax.containers[0],
             labels=[f"{rupees(v)}  ({p:.0f}%)" for v, p in zip(pay.values, pay_share.values)],
             padding=4)
plt.title("Cash and UPI bring in 95% of revenue")
plt.xlabel("")
plt.ylabel("Revenue (₹)")
plt.ylim(0, pay.max() * 1.15)
ax.yaxis.set_major_formatter(lambda value, pos: rupees(value) if value > 0 else "0")
save("06_revenue_by_payment.png")

# ---------------------------------------------------------
# CHART 7: Average ride distance per vehicle (successful rides only)
# ---------------------------------------------------------
print("CHART 7: Average distance per vehicle")
dist = success.groupby("Vehicle_Type")["Ride_Distance"].mean().sort_values(ascending=False)
print(dist.round(1))

plt.figure(figsize=(10, 5))
ax = sns.barplot(x=dist.values, y=dist.index, color=BLUE, saturation=1)
ax.bar_label(ax.containers[0], labels=[f"{v:.1f} km" for v in dist.values], padding=4)
plt.title("Autos do short trips (~10 km); every other vehicle averages ~25 km")
plt.xlabel("Average ride distance in km (successful rides only)")
plt.ylabel("")
plt.xlim(0, dist.max() * 1.2)
save("07_avg_distance_by_vehicle.png")

# ---------------------------------------------------------
# CHART 8: How much do rides cost? (successful rides only)
# ---------------------------------------------------------
print("CHART 8: Booking value distribution")
median_value = success["Booking_Value"].median()
print("Median fare:", median_value, " Average fare:", round(success["Booking_Value"].mean()))

plt.figure(figsize=(11, 5))
up_to_500 = (success["Booking_Value"] <= 500).mean() * 100
over_1000 = (success["Booking_Value"] > 1000).mean() * 100
print(f"Fares up to Rs 500: {up_to_500:.0f}%   Fares above Rs 1,000: {over_1000:.0f}%")
sns.histplot(success["Booking_Value"], binwidth=100, color=BLUE, alpha=1)
plt.axvline(median_value, color=ORANGE, linewidth=2, label=f"Median fare ₹{median_value:.0f}")
plt.legend()
plt.title(f"{up_to_500:.0f}% of fares are ₹500 or less; only {over_1000:.0f}% are above ₹1,000")
plt.xlabel("Booking value (₹)")
plt.ylabel("Number of rides")
save("08_booking_value_distribution.png")

# ---------------------------------------------------------
# CHART 9: Does a longer ride cost more? (successful rides only)
# ---------------------------------------------------------
print("CHART 9: Distance vs fare")
link = success["Ride_Distance"].corr(success["Booking_Value"])
print("Correlation between distance and fare:", round(link, 3))
sample = success.sample(5000, random_state=1)   # 5,000 dots are enough to see the pattern

plt.figure(figsize=(10, 6))
sns.scatterplot(data=sample, x="Ride_Distance", y="Booking_Value",
                color=BLUE, alpha=0.3, s=12, edgecolor=None)
plt.title(f"Fare does not rise with distance (correlation = {link:.3f})")
plt.xlabel("Ride distance (km)")
plt.ylabel("Booking value (₹)")
save("09_distance_vs_fare.png")

# ---------------------------------------------------------
# CHART 10: Ratings given to drivers vs ratings given to customers
# ---------------------------------------------------------
print("CHART 10: Ratings")
print("Average driver rating:", round(success["Driver_Ratings"].mean(), 2))
print("Average customer rating:", round(success["Customer_Rating"].mean(), 2))

driver_counts = success["Driver_Ratings"].value_counts().sort_index()      # how many 3.0s, 3.1s ... 5.0s
customer_counts = success["Customer_Rating"].value_counts().sort_index()

fig, (left, right) = plt.subplots(1, 2, figsize=(13, 5), sharey=True)     # same measure, so same scale
left.bar(driver_counts.index, driver_counts.values, width=0.08, color=BLUE)
left.set_title(f"Driver ratings (average {success['Driver_Ratings'].mean():.2f})")
left.set_xlabel("Stars")
left.set_ylabel("Number of rides")
right.bar(customer_counts.index, customer_counts.values, width=0.08, color=ORANGE)
right.set_title(f"Customer ratings (average {success['Customer_Rating'].mean():.2f})")
right.set_xlabel("Stars")
fig.suptitle("All ratings sit between 3 and 5 stars - nobody gave 1 or 2",
             fontweight="bold", x=0.01, ha="left")
save("10_ratings_distribution.png")

# ---------------------------------------------------------
# CHART 11: Money earned vs money lost to cancellations
# ---------------------------------------------------------
print("CHART 11: Earned vs lost revenue")
value_by_status = df.groupby("Booking_Status")["Booking_Value"].sum().sort_values()
print(value_by_status)
colours = [BLUE if s == "Success" else ORANGE for s in value_by_status.index]

plt.figure(figsize=(10, 5))
plt.barh(value_by_status.index, value_by_status.values, color=colours)
ax = plt.gca()
ax.bar_label(ax.containers[0], labels=[rupees(v) for v in value_by_status.values], padding=4)
lost = value_by_status.drop("Success").sum()
plt.title(f"OLA earned {rupees(value_by_status['Success'])} but lost {rupees(lost)} to failed bookings")
plt.xlabel("Booking value (blue = earned, orange = lost)")
plt.xlim(0, value_by_status.max() * 1.25)
ax.xaxis.set_major_formatter(lambda value, pos: rupees(value) if value > 0 else "0")
save("11_earned_vs_lost_revenue.png")

print()
print("All 11 charts saved in", OUT)
