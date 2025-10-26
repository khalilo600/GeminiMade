
import csv
from faker import Faker
import random

fake = Faker()

def generate_employees(num_employees=100):
    employees = []
    for i in range(1, num_employees + 1):
        employees.append({
            "EmployeeID": i,
            "FirstName": fake.first_name(),
            "LastName": fake.last_name(),
            "Email": fake.email(),
            "PhoneNumber": fake.phone_number(),
            "HireDate": fake.date_this_decade(),
            "DepartmentID": random.randint(1, 5),  # Assuming 5 departments
            "PositionID": random.randint(1, 10)   # Assuming 10 positions
        })
    return employees

def write_to_csv(employees):
    with open('employees.csv', mode='w', newline='') as csv_file:
        fieldnames = ["EmployeeID", "FirstName", "LastName", "Email", "PhoneNumber", "HireDate", "DepartmentID", "PositionID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for employee in employees:
            writer.writerow(employee)

if __name__ == "__main__":
    employees_data = generate_employees()
    write_to_csv(employees_data)
    print("Generated employees.csv with 100 records.")
