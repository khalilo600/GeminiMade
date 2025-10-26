
import pandas as pd
from faker import Faker
import random

# --- Configuration ---
NUM_LEADS = 10000  # Number of unique leads to generate
OUTPUT_CSV = "crm_data/leads.csv"
GEOGRAPHY_CSV = "PowerBIData and folders/csv_data/geography.csv"

fake = Faker()

def generate_leads():
    """Generates a leads dimension table."""
    print(f"Generating {NUM_LEADS} unique leads...")
    
    # Load Geography IDs
    try:
        geography_df = pd.read_csv(GEOGRAPHY_CSV)
        geography_ids = geography_df['GeographyID'].tolist()
        if not geography_ids:
            print(f"Error: No GeographyIDs found in {GEOGRAPHY_CSV}. Please ensure it's generated first.")
            return
    except FileNotFoundError:
        print(f"Error: {GEOGRAPHY_CSV} not found. Please ensure the geography table is generated.")
        return

    leads_data = []
    sources = ["Website", "Referral", "Campaign A", "Campaign B", "Social Media", "Event"]
    statuses = ["New", "Contacted", "Qualified", "Unqualified", "Converted"]

    for i in range(NUM_LEADS):
        leads_data.append({
            "LeadID": i + 1,
            "LeadName": fake.name(),
            "Email": fake.email(),
            "Phone": fake.phone_number(),
            "Source": random.choice(sources),
            "Status": random.choice(statuses),
            "GeographyID": random.choice(geography_ids)
        })

    df = pd.DataFrame(leads_data)
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Successfully saved leads table to {OUTPUT_CSV}")
    print("Here's a preview of the first 5 rows:")
    print(df.head())

if __name__ == "__main__":
    generate_leads()
