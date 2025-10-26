
import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

# --- Configuration ---
NUM_OPPORTUNITIES = 50000  # Number of opportunities to generate
OUTPUT_CSV = "crm_data/opportunities.csv"

CALENDAR_CSV = "PowerBIData and folders/csv_data/calendar.csv"
LEADS_CSV = "crm_data/leads.csv"
CUSTOMERS_CSV = "PowerBIData and folders/csv_data/customers.csv"

fake = Faker()

def generate_opportunities():
    """Generates a DataFrame of fake opportunities data."""
    print(f"Generating {NUM_OPPORTUNITIES} opportunities...")
    
    try:
        calendar_df = pd.read_csv(CALENDAR_CSV)
        calendar_df['Date'] = pd.to_datetime(calendar_df['Date'])
        dates = calendar_df['Date'].tolist()

        leads_df = pd.read_csv(LEADS_CSV)
        lead_ids = leads_df['LeadID'].tolist()

        customers_df = pd.read_csv(CUSTOMERS_CSV)
        customer_ids = customers_df['CustomerID'].tolist()

    except FileNotFoundError as e:
        print(f"Error: Dimension file not found: {e}. Please ensure all dimension tables are generated first.")
        return

    opportunities_data = []
    stages = ["Prospecting", "Qualification", "Needs Analysis", "Proposal", "Negotiation", "Closed Won", "Closed Lost"]

    for i in range(NUM_OPPORTUNITIES):
        creation_date = random.choice(dates)
        lead_id = random.choice(lead_ids)
        
        # Simulate close date after creation date
        close_date = fake.date_time_between(
            start_date=creation_date,
            end_date=creation_date + timedelta(days=random.randint(30, 365))
        )
        if close_date > datetime(2023, 12, 31): # Cap close date to our calendar range
            close_date = np.nan

        stage = random.choice(stages)
        amount = round(random.uniform(100, 100000), 2)
        probability = round(random.uniform(0.1, 0.9), 2)
        
        # Assign a customer ID if the opportunity is 'Closed Won'
        customer_id = random.choice(customer_ids) if stage == "Closed Won" else np.nan

        opportunities_data.append({
            "OpportunityID": 900000 + i,
            "LeadID": lead_id,
            "CustomerID": customer_id,
            "CreationDate": creation_date,
            "CloseDate": close_date,
            "Stage": stage,
            "Amount": amount,
            "Probability": probability
        })

    df = pd.DataFrame(opportunities_data)
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Successfully generated {len(df)} opportunities in '{OUTPUT_CSV}'.")
    print("Here's a preview of the first 5 rows:")
    print(df.head())

if __name__ == "__main__":
    generate_opportunities()
