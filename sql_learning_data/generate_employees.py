
import csv
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()

def generate_employees(num_records=100):
    employees = []
    for i in range(1, num_records + 1):
        employees.append({
            "EmployeeID": i,
            "FirstName": fake.first_name(),
            "LastName": fake.last_name(),
            "Email": fake.email(),
            "HireDate": fake.date_between(start_date='-10y', end_date='today').strftime('%Y-%m-%d'),
            "Salary": round(random.uniform(40000, 120000), 2),
            "DepartmentID": random.randint(1, 5) # Assuming 5 departments
        })
    return employees

def write_to_csv(data):
    with open('employees.csv', mode='w', newline='') as csv_file:
        fieldnames = ["EmployeeID", "FirstName", "LastName", "Email", "HireDate", "Salary", "DepartmentID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for record in data:
            writer.writerow(record)

if __name__ == "__main__":
    employees_data = generate_employees()
    write_to_csv(employees_data)
    print("Generated employees.csv with 100 records.")
