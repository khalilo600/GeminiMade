
import pandas as pd
from faker import Faker
import random

# --- Configuration ---
NUM_CUSTOMERS = 5000  # Number of unique customers to generate
OUTPUT_CSV = "csv_data/customers.csv"
GEOGRAPHY_CSV = "csv_data/geography.csv"

fake = Faker()

def generate_customers():
    """Generates a customers dimension table."""
    print(f"Generating {NUM_CUSTOMERS} unique customers...")
    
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

    customers_data = []
    customer_segments = ["Retail", "Wholesale", "Corporate", "VIP"]

    for i in range(NUM_CUSTOMERS):
        customers_data.append({
            "CustomerID": i + 1,
            "CustomerName": fake.name(),
            "Email": fake.email(),
            "CustomerSegment": random.choice(customer_segments),
            "GeographyID": random.choice(geography_ids)
        })

    df = pd.DataFrame(customers_data)
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Successfully saved customers table to {OUTPUT_CSV}")
    print(df.head())

if __name__ == "__main__":
    generate_customers()
