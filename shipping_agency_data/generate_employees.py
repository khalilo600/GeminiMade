
import csv
from faker import Faker

fake = Faker()

def generate_employees(num_employees=50):
    employees = []
    job_titles = ["Manager", "Accountant", "Clerk", "Driver", "Warehouse Worker"]
    for i in range(1, num_employees + 1):
        employees.append({
            "EmployeeID": i,
            "FirstName": fake.first_name(),
            "LastName": fake.last_name(),
            "JobTitle": fake.random_element(elements=job_titles),
            "PhoneNumber": fake.phone_number(),
            "Email": fake.email()
        })
    return employees

def write_to_csv(employees):
    with open('employees.csv', mode='w', newline='') as csv_file:
        fieldnames = ["EmployeeID", "FirstName", "LastName", "JobTitle", "PhoneNumber", "Email"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for employee in employees:
            writer.writerow(employee)

if __name__ == "__main__":
    employees_data = generate_employees()
    write_to_csv(employees_data)
    print("Generated employees.csv with 50 records.")
