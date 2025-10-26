
import pandas as pd
from faker import Faker
import random

# --- Configuration ---
NUM_DEPARTMENTS = 5  # Number of unique departments to generate
OUTPUT_CSV = "departments.csv"

fake = Faker()

def generate_departments():
    """Generates a departments table."""
    print(f"Generating {NUM_DEPARTMENTS} unique departments...")
    
    departments_data = []
    department_names = [
        "Mathematics", "English", "Science", "History", "Art"
    ]

    for i in range(NUM_DEPARTMENTS):
        departments_data.append({
            "DepartmentID": i + 1,
            "DepartmentName": department_names[i]
        })

    df = pd.DataFrame(departments_data)
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Successfully saved Departments table to {OUTPUT_CSV}")
    print("Here's a preview of the first 5 rows:")
    print(df.head())

if __name__ == "__main__":
    generate_departments()
