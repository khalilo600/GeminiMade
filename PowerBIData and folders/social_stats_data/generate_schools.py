
import pandas as pd
from faker import Faker
import random

# --- Configuration ---
NUM_SCHOOLS = 200  # Number of unique schools to generate
OUTPUT_CSV = "social_stats_data/schools.csv"
GEOGRAPHY_CSV = "csv_data/geography.csv"

fake = Faker()

def generate_schools():
    """Generates a schools dimension table."""
    print(f"Generating {NUM_SCHOOLS} unique schools...")
    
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

    schools_data = []
    school_types = ["Primary", "Secondary", "University", "Vocational"]

    for i in range(NUM_SCHOOLS):
        schools_data.append({
            "SchoolID": i + 1,
            "SchoolName": fake.company() + " " + random.choice(["School", "Academy", "University", "Institute"]),
            "SchoolType": random.choice(school_types),
            "GeographyID": random.choice(geography_ids)
        })

    df = pd.DataFrame(schools_data)
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Successfully saved schools table to {OUTPUT_CSV}")
    print("Here's a preview of the first 5 rows:")
    print(df.head())

if __name__ == "__main__":
    generate_schools()
