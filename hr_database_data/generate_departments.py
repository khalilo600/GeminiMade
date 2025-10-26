
import csv
from faker import Faker

fake = Faker()

def generate_departments(num_departments=5):
    departments = []
    department_names = ["Human Resources", "Engineering", "Sales", "Marketing", "Finance"]
    for i in range(1, num_departments + 1):
        departments.append({
            "DepartmentID": i,
            "DepartmentName": department_names[i-1]
        })
    return departments

def write_to_csv(departments):
    with open('departments.csv', mode='w', newline='') as csv_file:
        fieldnames = ["DepartmentID", "DepartmentName"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for department in departments:
            writer.writerow(department)

if __name__ == "__main__":
    departments_data = generate_departments()
    write_to_csv(departments_data)
    print("Generated departments.csv with 5 records.")
