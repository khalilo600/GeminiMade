
import pandas as pd
import random

# --- Configuration ---
OUTPUT_CSV = "public_health_data/diseases.csv"

diseases_list = [
    {"name": "Influenza", "type": "Infectious"},
    {"name": "Common Cold", "type": "Infectious"},
    {"name": "COVID-19", "type": "Infectious"},
    {"name": "Tuberculosis", "type": "Infectious"},
    {"name": "Malaria", "type": "Infectious"},
    {"name": "Diabetes Type 2", "type": "Chronic"},
    {"name": "Hypertension", "type": "Chronic"},
    {"name": "Asthma", "type": "Chronic"},
    {"name": "Arthritis", "type": "Chronic"},
    {"name": "Depression", "type": "Mental Health"},
    {"name": "Anxiety Disorder", "type": "Mental Health"},
    {"name": "Schizophrenia", "type": "Mental Health"},
    {"name": "Migraine", "type": "Neurological"},
    {"name": "Epilepsy", "type": "Neurological"},
    {"name": "Alzheimer's Disease", "type": "Neurological"},
    {"name": "Cancer (General)", "type": "Oncological"},
    {"name": "Heart Disease", "type": "Cardiovascular"},
    {"name": "Stroke", "type": "Cardiovascular"},
    {"name": "Obesity", "type": "Metabolic"},
    {"name": "Allergies", "type": "Immune"},
]

def generate_diseases():
    """Generates a diseases dimension table."""
    print("Generating diseases dimension table...")
    
    df = pd.DataFrame(diseases_list)
    df.insert(0, 'DiseaseID', range(1, len(df) + 1))

    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Successfully saved diseases table to {OUTPUT_CSV}")
    print("Here's a preview of the first 5 rows:")
    print(df.head())

if __name__ == "__main__":
    generate_diseases()
