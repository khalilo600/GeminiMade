
import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

# --- Configuration ---
NUM_HEALTH_RECORDS = 50000  # Number of health records to generate
OUTPUT_CSV = "public_health_data/health_records.csv"

CALENDAR_CSV = "csv_data/calendar.csv"
PERSONS_CSV = "public_health_data/persons.csv"
DISEASES_CSV = "public_health_data/diseases.csv"

fake = Faker()

def generate_health_records():
    """Generates a DataFrame of fake health records data."""
    print(f"Generating {NUM_HEALTH_RECORDS} health records...")
    
    try:
        calendar_df = pd.read_csv(CALENDAR_CSV)
        # Ensure Date is datetime for comparison
        calendar_df['Date'] = pd.to_datetime(calendar_df['Date'])
        dates = calendar_df['Date'].tolist()

        persons_df = pd.read_csv(PERSONS_CSV)
        person_ids = persons_df['PersonID'].tolist()

        diseases_df = pd.read_csv(DISEASES_CSV)
        disease_ids = diseases_df['DiseaseID'].tolist()

    except FileNotFoundError as e:
        print(f"Error: Dimension file not found: {e}. Please ensure all dimension tables are generated first.")
        return

    health_records_data = []
    outcomes = ["Recovered", "Hospitalized", "Fatal", "Managed"]
    vaccination_statuses = ["Vaccinated", "Unvaccinated", "Partially Vaccinated"]

    for i in range(NUM_HEALTH_RECORDS):
        record_date = random.choice(dates)
        person_id = random.choice(person_ids)
        disease_id = random.choice(disease_ids)
        
        # Ensure diagnosis date is on or before record date
        diagnosis_date = fake.date_time_between(
            start_date=record_date - timedelta(days=365),
            end_date=record_date
        )

        health_records_data.append({
            "RecordID": 300000 + i,
            "Date": record_date,
            "PersonID": person_id,
            "DiseaseID": disease_id,
            "DiagnosisDate": diagnosis_date,
            "Outcome": random.choice(outcomes),
            "VaccinationStatus": random.choice(vaccination_statuses)
        })

    df = pd.DataFrame(health_records_data)
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Successfully generated {len(df)} health records in '{OUTPUT_CSV}'.")
    print("Here's a preview of the first 5 rows:")
    print(df.head())

if __name__ == "__main__":
    generate_health_records()
