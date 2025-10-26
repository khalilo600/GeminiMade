
import csv
from faker import Faker
import random

fake = Faker()

def generate_employees(num_employees=50):
    employees = []
    roles = ["Project Manager", "Developer", "Designer", "QA Engineer", "Business Analyst"]
    for i in range(1, num_employees + 1):
        employees.append({
            "EmployeeID": i,
            "FirstName": fake.first_name(),
            "LastName": fake.last_name(),
            "Email": fake.email(),
            "Role": random.choice(roles)
        })
    return employees

def write_to_csv(employees):
    with open('employees.csv', mode='w', newline='') as csv_file:
        fieldnames = ["EmployeeID", "FirstName", "LastName", "Email", "Role"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for employee in employees:
            writer.writerow(employee)

if __name__ == "__main__":
    employees_data = generate_employees()
    write_to_csv(employees_data)
    print("Generated employees.csv with 50 records.")
