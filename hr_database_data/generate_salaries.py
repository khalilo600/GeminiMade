
import csv
from faker import Faker
import random

fake = Faker()

def generate_salaries(num_salaries=100):
    salaries = []
    for i in range(1, num_salaries + 1):
        salaries.append({
            "SalaryID": i,
            "EmployeeID": i,  # Assuming one salary record per employee
            "Amount": round(random.uniform(40000, 150000), 2),
            "EffectiveDate": fake.date_this_decade(),
            "EndDate": fake.date_this_year() if random.random() < 0.5 else None # Some salaries might not have an end date yet
        })
    return salaries

def write_to_csv(salaries):
    with open('salaries.csv', mode='w', newline='') as csv_file:
        fieldnames = ["SalaryID", "EmployeeID", "Amount", "EffectiveDate", "EndDate"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for salary in salaries:
            writer.writerow(salary)

if __name__ == "__main__":
    salaries_data = generate_salaries()
    write_to_csv(salaries_data)
    print("Generated salaries.csv with 100 records.")
