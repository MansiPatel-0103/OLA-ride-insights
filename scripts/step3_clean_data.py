# step3_clean_data.py
# Clean the OLA data and save a cleaned copy

import os
import pandas as pd

# ---------------------------------------------------------
# 1. Open the raw data
# ---------------------------------------------------------
print("Opening the OLA data... please wait")
df = pd.read_excel("data/raw/OLA_DataSet.xlsx", sheet_name="July")
print("Rows before cleaning:", df.shape[0])
print("Columns before cleaning:", df.shape[1])
print()

# ---------------------------------------------------------
# 2. Remove the column we don't need
# ---------------------------------------------------------
df = df.drop(columns=["Vehicle Images"])

# ---------------------------------------------------------
# 3. Fill empty TEXT boxes with "Not Applicable"
# ---------------------------------------------------------
text_columns = [
    "Canceled_Rides_by_Customer",
    "Canceled_Rides_by_Driver",
    "Incomplete_Rides",
    "Incomplete_Rides_Reason",
    "Payment_Method",
]

for column in text_columns:
    df[column] = df[column].fillna("Not Applicable")

# Number columns (V_TAT, C_TAT, Driver_Ratings, Customer_Rating)
# are left empty on purpose: filling them with 0 would give wrong averages.

# ---------------------------------------------------------
# 4. Add new helpful columns
# ---------------------------------------------------------
df["Hour"] = df["Date"].dt.hour              # 0 to 23
df["Day_Name"] = df["Date"].dt.day_name()    # Monday, Tuesday...
df["Date"] = df["Date"].dt.date              # keep only the date (the time is already in the Time column)

# Revenue = money actually earned (successful rides only, 0 for the rest)
df["Revenue"] = df["Booking_Value"].where(df["Booking_Status"] == "Success", 0)

# ---------------------------------------------------------
# 5. Check the result
# ---------------------------------------------------------
print("Rows after cleaning:", df.shape[0])
print("Columns after cleaning:", df.shape[1])
print()
print("Empty boxes left in each column:")
print(df.isnull().sum())
print()
print("Total revenue (successful rides only): Rs", df["Revenue"].sum())
print()

# ---------------------------------------------------------
# 6. Save the cleaned data as a new file
# ---------------------------------------------------------
os.makedirs("data/processed", exist_ok=True)
df.to_csv("data/processed/ola_clean.csv", index=False)
print("Saved! Cleaned file: data/processed/ola_clean.csv")