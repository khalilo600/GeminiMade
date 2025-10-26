
import pandas as pd
from datetime import datetime, timedelta

# --- Configuration ---
START_DATE = datetime(2022, 1, 1)
END_DATE = datetime(2023, 12, 31)
OUTPUT_CSV = "csv_data/calendar.csv"

def generate_calendar():
    """Generates a calendar dimension table."""
    print(f"Generating calendar table from {START_DATE.date()} to {END_DATE.date()}...")
    
    date_range = pd.date_range(START_DATE, END_DATE)
    
    df = pd.DataFrame(date_range, columns=["Date"])
    
    df["Year"] = df["Date"].dt.year
    df["Quarter"] = df["Date"].dt.quarter
    df["Month"] = df["Date"].dt.month
    df["MonthName"] = df["Date"].dt.strftime("%B")
    df["Day"] = df["Date"].dt.day
    df["DayOfWeek"] = df["Date"].dt.dayofweek # Monday=0, Sunday=6
    df["DayName"] = df["Date"].dt.strftime("%A")
    df["IsWeekend"] = df["DayOfWeek"].isin([5, 6])
    
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Successfully saved calendar table to {OUTPUT_CSV}")
    print(df.head())

if __name__ == "__main__":
    generate_calendar()
