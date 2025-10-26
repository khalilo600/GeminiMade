
import csv
import random

def generate_assignments(num_assignments=200):
    assignments = []
    for i in range(1, num_assignments + 1):
        assignments.append({
            "AssignmentID": i,
            "TaskID": random.randint(1, 200),  # Assuming 200 tasks
            "EmployeeID": random.randint(1, 50)  # Assuming 50 employees
        })
    return assignments

def write_to_csv(assignments):
    with open('assignments.csv', mode='w', newline='') as csv_file:
        fieldnames = ["AssignmentID", "TaskID", "EmployeeID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for assignment in assignments:
            writer.writerow(assignment)

if __name__ == "__main__":
    assignments_data = generate_assignments()
    write_to_csv(assignments_data)
    print("Generated assignments.csv with 200 records.")
