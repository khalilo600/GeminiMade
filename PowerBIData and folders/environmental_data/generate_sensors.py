
import pandas as pd
from faker import Faker
import random
from datetime import datetime, timedelta

# --- Configuration ---
NUM_SENSORS = 150  # Number of unique sensors to generate
OUTPUT_CSV = "environmental_data/sensors.csv"
GEOGRAPHY_CSV = "csv_data/geography.csv"

fake = Faker()

def generate_sensors():
    """Generates a sensors dimension table."""
    print(f"Generating {NUM_SENSORS} unique sensors...")
    
    # Load Geography IDs
    try:
        geography_df = pd.read_csv(GEOGRAPHY_CSV)
        geography_ids = geography_df['GeographyID'].tolist()
        if not geography_ids:
            print(f"Error: No GeographyIDs found in {GEOGRAPHY_CSV}. Please ensure it's generated first.")
            return
    except FileNotFoundError:
        print(f"Error: {GEOGRAPHY_CSV} not found. Please generate the geography table first.")
        return

    sensors_data = []
    sensor_types = ["Air Quality", "Temperature", "Humidity", "Pressure", "Noise Level"]
    start_date_range = datetime(2020, 1, 1)
    end_date_range = datetime(2023, 12, 31)

    for i in range(NUM_SENSORS):
        sensors_data.append({
            "SensorID": i + 1,
            "SensorType": random.choice(sensor_types),
            "InstallationDate": fake.date_time_between(start_date=start_date_range, end_date=end_date_range).date(),
            "GeographyID": random.choice(geography_ids)
        })

    df = pd.DataFrame(sensors_data)
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Successfully saved sensors table to {OUTPUT_CSV}")
    print("Here's a preview of the first 5 rows:")
    print(df.head())

if __name__ == "__main__":
    generate_sensors()
