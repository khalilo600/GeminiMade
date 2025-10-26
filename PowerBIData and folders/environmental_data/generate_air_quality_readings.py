
import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

# --- Configuration ---
NUM_READINGS = 200000  # Number of air quality readings to generate
OUTPUT_CSV = "environmental_data/air_quality_readings.csv"

CALENDAR_CSV = "csv_data/calendar.csv"
SENSORS_CSV = "environmental_data/sensors.csv"

fake = Faker()

def generate_air_quality_readings():
    """Generates a DataFrame of fake air quality readings data."""
    print(f"Generating {NUM_READINGS} air quality readings...")
    
    try:
        calendar_df = pd.read_csv(CALENDAR_CSV)
        # Ensure Date is datetime for comparison
        calendar_df['Date'] = pd.to_datetime(calendar_df['Date'])
        dates = calendar_df['Date'].tolist()

        sensors_df = pd.read_csv(SENSORS_CSV)
        sensor_ids = sensors_df['SensorID'].tolist()

    except FileNotFoundError as e:
        print(f"Error: Dimension file not found: {e}. Please ensure all dimension tables are generated first.")
        return

    readings_data = []
    pollutants = ["PM2.5", "PM10", "O3", "NO2", "SO2", "CO"]
    units = {"PM2.5": "µg/m³", "PM10": "µg/m³", "O3": "ppb", "NO2": "ppb", "SO2": "ppb", "CO": "ppm"}
    value_ranges = {
        "PM2.5": (5, 50), "PM10": (10, 100), "O3": (20, 100), 
        "NO2": (10, 80), "SO2": (5, 50), "CO": (0.5, 10)
    }

    for i in range(NUM_READINGS):
        reading_date = random.choice(dates)
        sensor_id = random.choice(sensor_ids)
        pollutant = random.choice(pollutants)
        value = round(random.uniform(value_ranges[pollutant][0], value_ranges[pollutant][1]), 2)
        unit = units[pollutant]

        readings_data.append({
            "ReadingID": 600000 + i,
            "Date": reading_date,
            "SensorID": sensor_id,
            "Pollutant": pollutant,
            "Value": value,
            "Unit": unit
        })

    df = pd.DataFrame(readings_data)
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Successfully generated {len(df)} air quality readings in '{OUTPUT_CSV}'.")
    print("Here's a preview of the first 5 rows:")
    print(df.head())

if __name__ == "__main__":
    generate_air_quality_readings()
