
import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

# --- Configuration ---
NUM_ENROLLMENTS = 75000  # Number of enrollment records to generate
OUTPUT_CSV = "social_stats_data/enrollment.csv"

CALENDAR_CSV = "csv_data/calendar.csv"
PERSONS_CSV = "public_health_data/persons.csv"
SCHOOLS_CSV = "social_stats_data/schools.csv"

fake = Faker()

def generate_enrollments():
    """Generates a DataFrame of fake enrollment data."""
    print(f"Generating {NUM_ENROLLMENTS} enrollment records...")
    
    try:
        calendar_df = pd.read_csv(CALENDAR_CSV)
        # Ensure Date is datetime for comparison
        calendar_df['Date'] = pd.to_datetime(calendar_df['Date'])
        dates = calendar_df['Date'].tolist()

        persons_df = pd.read_csv(PERSONS_CSV)
        person_ids = persons_df['PersonID'].tolist()

        schools_df = pd.read_csv(SCHOOLS_CSV)
        school_ids = schools_df['SchoolID'].tolist()

    except FileNotFoundError as e:
        print(f"Error: Dimension file not found: {e}. Please ensure all dimension tables are generated first.")
        return

    enrollment_data = []
    enrollment_statuses = ["Full-time", "Part-time", "On Leave"]
    grade_levels = ["Kindergarten", "1st Grade", "2nd Grade", "3rd Grade", "4th Grade", "5th Grade",
                    "6th Grade", "7th Grade", "8th Grade", "9th Grade", "10th Grade", "11th Grade", "12th Grade"]
    degree_programs = ["B.A. Computer Science", "B.S. Engineering", "M.A. History", "Ph.D. Physics", "Associate of Arts"]

    for i in range(NUM_ENROLLMENTS):
        enrollment_date = random.choice(dates)
        person_id = random.choice(person_ids)
        school_id = random.choice(school_ids)
        enrollment_status = random.choice(enrollment_statuses)

        # Determine grade level or degree program based on school type (simulated)
        school_type = schools_df[schools_df['SchoolID'] == school_id]['SchoolType'].iloc[0]
        if school_type == "University":
            program = random.choice(degree_programs)
            grade_level = np.nan # Not applicable
        elif school_type == "Primary" or school_type == "Secondary":
            grade_level = random.choice(grade_levels)
            program = np.nan # Not applicable
        else: # Vocational or other
            grade_level = random.choice(["Level 1", "Level 2", "Apprenticeship"])
            program = np.nan

        gpa = round(random.uniform(2.0, 4.0), 2) if school_type != "Primary" else np.nan

        enrollment_data.append({
            "EnrollmentID": 400000 + i,
            "Date": enrollment_date,
            "PersonID": person_id,
            "SchoolID": school_id,
            "GradeLevel": grade_level,
            "DegreeProgram": program,
            "EnrollmentStatus": enrollment_status,
            "GPA": gpa
        })

    df = pd.DataFrame(enrollment_data)
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Successfully generated {len(df)} enrollment records in '{OUTPUT_CSV}'.")
    print("Here's a preview of the first 5 rows:")
    print(df.head())

if __name__ == "__main__":
    generate_enrollments()
