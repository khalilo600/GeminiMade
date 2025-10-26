
import pandas as pd
from faker import Faker
import random

# --- Configuration ---
NUM_COMPANIES = 300  # Number of unique companies to generate
OUTPUT_CSV = "social_stats_data/companies.csv"
GEOGRAPHY_CSV = "csv_data/geography.csv"

fake = Faker()

def generate_companies():
    """Generates a companies dimension table."""
    print(f"Generating {NUM_COMPANIES} unique companies...")
    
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

    companies_data = []
    industries = ["Technology", "Finance", "Healthcare", "Retail", "Manufacturing", "Education", "Government", "Hospitality"]

    for i in range(NUM_COMPANIES):
        companies_data.append({
            "CompanyID": i + 1,
            "CompanyName": fake.company(),
            "Industry": random.choice(industries),
            "GeographyID": random.choice(geography_ids)
        })

    df = pd.DataFrame(companies_data)
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Successfully saved companies table to {OUTPUT_CSV}")
    print("Here's a preview of the first 5 rows:")
    print(df.head())

if __name__ == "__main__":
    generate_companies()
