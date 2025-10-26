
import pandas as pd
from faker import Faker
import random

# --- Configuration ---
NUM_DOCTORS = 500  # Number of unique doctors to generate
OUTPUT_CSV = "hospital_data/doctors.csv"
HOSPITALS_CSV = "hospital_data/hospitals.csv"

fake = Faker()

def generate_doctors():
    """Generates a doctors dimension table."""
    print(f"Generating {NUM_DOCTORS} unique doctors...")
    
    # Load Hospital IDs
    try:
        hospitals_df = pd.read_csv(HOSPITALS_CSV)
        hospital_ids = hospitals_df['HospitalID'].tolist()
        if not hospital_ids:
            print(f"Error: No HospitalIDs found in {HOSPITALS_CSV}. Please ensure it's generated first.")
            return
    except FileNotFoundError:
        print(f"Error: {HOSPITALS_CSV} not found. Please generate the hospitals table first.")
        return

    doctors_data = []
    specialties = [
        "Cardiology", "Pediatrics", "General Practice", "Dermatology",
        "Neurology", "Oncology", "Orthopedics", "Psychiatry", "Surgery",
        "Emergency Medicine", "Radiology", "Anesthesiology"
    ]

    for i in range(NUM_DOCTORS):
        doctors_data.append({
            "DoctorID": i + 1,
            "DoctorName": fake.name(),
            "Specialty": random.choice(specialties),
            "HospitalID": random.choice(hospital_ids)
        })

    df = pd.DataFrame(doctors_data)
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Successfully saved doctors table to {OUTPUT_CSV}")
    print("Here's a preview of the first 5 rows:")
    print(df.head())

if __name__ == "__main__":
    generate_doctors()
