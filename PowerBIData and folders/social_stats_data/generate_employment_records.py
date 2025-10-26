
import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

# --- Configuration ---
NUM_EMPLOYMENT_RECORDS = 150000  # Number of employment records to generate
OUTPUT_CSV = "social_stats_data/employment_records.csv"

CALENDAR_CSV = "csv_data/calendar.csv"
PERSONS_CSV = "public_health_data/persons.csv"
COMPANIES_CSV = "social_stats_data/companies.csv"

fake = Faker()

def generate_employment_records():
    """Generates a DataFrame of fake employment records data."""
    print(f"Generating {NUM_EMPLOYMENT_RECORDS} employment records...")
    
    try:
        calendar_df = pd.read_csv(CALENDAR_CSV)
        # Ensure Date is datetime for comparison
        calendar_df['Date'] = pd.to_datetime(calendar_df['Date'])
        dates = calendar_df['Date'].tolist()

        persons_df = pd.read_csv(PERSONS_CSV)
        person_ids = persons_df['PersonID'].tolist()

        companies_df = pd.read_csv(COMPANIES_CSV)
        company_ids = companies_df['CompanyID'].tolist()

    except FileNotFoundError as e:
        print(f"Error: Dimension file not found: {e}. Please ensure all dimension tables are generated first.")
        return

    employment_data = []
    job_titles = ["Software Engineer", "Data Analyst", "Project Manager", "Marketing Specialist",
                  "Accountant", "HR Manager", "Sales Representative", "Customer Service Rep",
                  "Operations Manager", "Graphic Designer", "Teacher", "Nurse", "Doctor"]
    employment_statuses = ["Full-time", "Part-time", "Contractor", "Intern", "Unemployed"]

    for i in range(NUM_EMPLOYMENT_RECORDS):
        start_date = random.choice(dates)
        person_id = random.choice(person_ids)
        company_id = random.choice(company_ids) if random.random() > 0.1 else np.nan # Some people are unemployed
        
        end_date = np.nan
        if not pd.isna(company_id) and random.random() > 0.3: # 70% chance of having an end date if employed
            end_date = fake.date_time_between(start_date=start_date, end_date=start_date + timedelta(days=365*5))
            if end_date > datetime(2023, 12, 31): # Cap end date to our calendar range
                end_date = np.nan

        salary = round(random.uniform(30000, 150000), 2) if not pd.isna(company_id) else np.nan
        job_title = random.choice(job_titles) if not pd.isna(company_id) else np.nan
        employment_status = random.choice(employment_statuses) if not pd.isna(company_id) else "Unemployed"

        employment_data.append({
            "EmploymentID": 500000 + i,
            "StartDate": start_date,
            "EndDate": end_date,
            "PersonID": person_id,
            "CompanyID": company_id,
            "JobTitle": job_title,
            "Salary": salary,
            "EmploymentStatus": employment_status
        })

    df = pd.DataFrame(employment_data)
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Successfully generated {len(df)} employment records in '{OUTPUT_CSV}'.")
    print("Here's a preview of the first 5 rows:")
    print(df.head())

if __name__ == "__main__":
    generate_employment_records()
