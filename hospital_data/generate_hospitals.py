
import pandas as pd
from faker import Faker
import random

# --- Configuration ---
NUM_HOSPITALS = 100  # Number of unique hospitals to generate
OUTPUT_CSV = "hospital_data/hospitals.csv"
GEOGRAPHY_CSV = "/home/nk/Documents/gemini_Oct/PowerBIData and folders/csv_data/geography.csv"

fake = Faker()

def generate_hospitals():
    """Generates a hospitals dimension table."""
    print(f"Generating {NUM_HOSPITALS} unique hospitals...")
    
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

    hospitals_data = []
    hospital_types = ["General Hospital", "Specialty Clinic", "Urgent Care", "Medical Center", "Children's Hospital"]

    for i in range(NUM_HOSPITALS):
        hospitals_data.append({
            "HospitalID": i + 1,
            "HospitalName": fake.company() + " " + random.choice(["Hospital", "Medical Center", "Clinic"]),
            "HospitalType": random.choice(hospital_types),
            "GeographyID": random.choice(geography_ids)
        })

    df = pd.DataFrame(hospitals_data)
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Successfully saved hospitals table to {OUTPUT_CSV}")
    print("Here's a preview of the first 5 rows:")
    print(df.head())

if __name__ == "__main__":
    generate_hospitals()
