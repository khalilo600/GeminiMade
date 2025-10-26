
import pandas as pd
from faker import Faker
import random

# --- Configuration ---
NUM_PERSONS = 10000  # Number of unique persons to generate
OUTPUT_CSV = "public_health_data/persons.csv"
GEOGRAPHY_CSV = "csv_data/geography.csv"

fake = Faker()

def generate_persons():
    """Generates a persons dimension table."""
    print(f"Generating {NUM_PERSONS} unique persons...")
    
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

    persons_data = []
    age_groups = ["0-17", "18-34", "35-54", "55-74", "75+"]
    genders = ["Male", "Female", "Other"]
    ethnicities = ["White", "Black", "Asian", "Hispanic", "Other"]
    income_levels = ["Low", "Medium", "High"]

    for i in range(NUM_PERSONS):
        persons_data.append({
            "PersonID": i + 1,
            "AgeGroup": random.choice(age_groups),
            "Gender": random.choice(genders),
            "Ethnicity": random.choice(ethnicities),
            "IncomeLevel": random.choice(income_levels),
            "GeographyID": random.choice(geography_ids)
        })

    df = pd.DataFrame(persons_data)
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Successfully saved persons table to {OUTPUT_CSV}")
    print("Here's a preview of the first 5 rows:")
    print(df.head())

if __name__ == "__main__":
    generate_persons()
