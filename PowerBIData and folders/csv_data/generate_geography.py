
import pandas as pd
from faker import Faker

# --- Configuration ---
NUM_LOCATIONS = 500 # Number of unique locations to generate
OUTPUT_CSV = "PowerBIData and folders/csv_data/geography.csv"

fake = Faker()

def generate_geography():
    """Generates a geography dimension table."""
    print(f"Generating {NUM_LOCATIONS} unique locations...")
    locations = set()
    while len(locations) < NUM_LOCATIONS:
        locations.add((fake.city(), fake.state(), fake.country()))

    df = pd.DataFrame(list(locations), columns=["City", "State", "Country"])
    df.insert(0, 'GeographyID', range(1, len(df) + 1))

    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Successfully saved geography table to {OUTPUT_CSV}")
    print(df.head())

if __name__ == "__main__":
    generate_geography()
