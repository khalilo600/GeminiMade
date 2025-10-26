
import csv

def generate_departments():
    departments = [
        {"DepartmentID": 1, "DepartmentName": "Sales"},
        {"DepartmentID": 2, "DepartmentName": "Marketing"},
        {"DepartmentID": 3, "DepartmentName": "Engineering"},
        {"DepartmentID": 4, "DepartmentName": "Human Resources"},
        {"DepartmentID": 5, "DepartmentName": "Finance"}
    ]
    return departments

def write_to_csv(data):
    with open('departments.csv', mode='w', newline='') as csv_file:
        fieldnames = ["DepartmentID", "DepartmentName"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for record in data:
            writer.writerow(record)

if __name__ == "__main__":
    departments_data = generate_departments()
    write_to_csv(departments_data)
    print("Generated departments.csv with 5 records.")
