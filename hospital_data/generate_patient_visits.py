
import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

# --- Configuration ---
NUM_PATIENT_VISITS = 100000  # Number of patient visits to generate
OUTPUT_CSV = "hospital_data/patient_visits.csv"

CALENDAR_CSV = "PowerBIData and folders/csv_data/calendar.csv"
PERSONS_CSV = "PowerBIData and folders/public_health_data/persons.csv"
HOSPITALS_CSV = "hospital_data/hospitals.csv"
DOCTORS_CSV = "hospital_data/doctors.csv"
DISEASES_CSV = "PowerBIData and folders/public_health_data/diseases.csv"

fake = Faker()

def generate_patient_visits():
    """Generates a DataFrame of fake patient visits data."""
    print(f"Generating {NUM_PATIENT_VISITS} patient visits...")
    
    try:
        calendar_df = pd.read_csv(CALENDAR_CSV)
        calendar_df['Date'] = pd.to_datetime(calendar_df['Date'])
        dates = calendar_df['Date'].tolist()

        persons_df = pd.read_csv(PERSONS_CSV)
        person_ids = persons_df['PersonID'].tolist()

        hospitals_df = pd.read_csv(HOSPITALS_CSV)
        hospital_ids = hospitals_df['HospitalID'].tolist()

        doctors_df = pd.read_csv(DOCTORS_CSV)
        doctor_ids = doctors_df['DoctorID'].tolist()

        diseases_df = pd.read_csv(DISEASES_CSV)
        disease_names = diseases_df['name'].tolist()

    except FileNotFoundError as e:
        print(f"Error: Dimension file not found: {e}. Please ensure all dimension tables are generated first.")
        return

    patient_visits_data = []
    reasons_for_visit = [
        "Routine Check-up", "Follow-up", "Emergency", "Consultation",
        "Vaccination", "Injury", "Illness", "Surgery"
    ]

    for i in range(NUM_PATIENT_VISITS):
        visit_date = random.choice(dates)
        person_id = random.choice(person_ids)
        hospital_id = random.choice(hospital_ids)
        doctor_id = random.choice(doctor_ids)
        reason = random.choice(reasons_for_visit)
        diagnosis = random.choice(disease_names) if random.random() > 0.2 else "None"
        treatment_cost = round(random.uniform(50, 5000), 2)

        patient_visits_data.append({
            "VisitID": 800000 + i,
            "VisitDate": visit_date,
            "PersonID": person_id,
            "HospitalID": hospital_id,
            "DoctorID": doctor_id,
            "ReasonForVisit": reason,
            "Diagnosis": diagnosis,
            "TreatmentCost": treatment_cost
        })

    df = pd.DataFrame(patient_visits_data)
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Successfully generated {len(df)} patient visits in '{OUTPUT_CSV}'.")
    print("Here's a preview of the first 5 rows:")
    print(df.head())

if __name__ == "__main__":
    generate_patient_visits()
