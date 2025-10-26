
import csv
from faker import Faker
import random

fake = Faker()

def generate_benefits(num_benefits=100):
    benefits = []
    benefit_types = ["Health Insurance", "Dental Insurance", "Vision Insurance", "401K", "Life Insurance"]
    statuses = ["Enrolled", "Waived"]
    for i in range(1, num_benefits + 1):
        benefits.append({
            "BenefitID": i,
            "EmployeeID": i,  # Assuming one benefit record per employee
            "BenefitType": random.choice(benefit_types),
            "EnrollmentDate": fake.date_this_year(),
            "Status": random.choice(statuses)
        })
    return benefits

def write_to_csv(benefits):
    with open('benefits.csv', mode='w', newline='') as csv_file:
        fieldnames = ["BenefitID", "EmployeeID", "BenefitType", "EnrollmentDate", "Status"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for benefit in benefits:
            writer.writerow(benefit)

if __name__ == "__main__":
    benefits_data = generate_benefits()
    write_to_csv(benefits_data)
    print("Generated benefits.csv with 100 records.")
