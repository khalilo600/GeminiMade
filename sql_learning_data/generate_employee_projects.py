
import csv
import random

def generate_employee_projects(num_records=200):
    employee_projects = []
    for i in range(1, num_records + 1):
        employee_projects.append({
            "AssignmentID": i,
            "EmployeeID": random.randint(1, 100), # Assuming 100 employees
            "ProjectID": random.randint(1, 50)   # Assuming 50 projects
        })
    return employee_projects

def write_to_csv(data):
    with open('employee_projects.csv', mode='w', newline='') as csv_file:
        fieldnames = ["AssignmentID", "EmployeeID", "ProjectID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for record in data:
            writer.writerow(record)

if __name__ == "__main__":
    employee_projects_data = generate_employee_projects()
    write_to_csv(employee_projects_data)
    print("Generated employee_projects.csv with 200 records.")
