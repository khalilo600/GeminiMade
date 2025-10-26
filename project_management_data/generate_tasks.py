
import csv
from faker import Faker
import random

fake = Faker()

def generate_tasks(num_tasks=200):
    tasks = []
    statuses = ["To Do", "In Progress", "Done", "Blocked"]
    for i in range(1, num_tasks + 1):
        due_date = fake.date_between(start_date="-1y", end_date="+1y")
        tasks.append({
            "TaskID": i,
            "ProjectID": random.randint(1, 50),  # Assuming 50 projects
            "TaskName": fake.sentence(nb_words=4),
            "Description": fake.paragraph(),
            "DueDate": due_date,
            "Status": random.choice(statuses),
            "AssignedToEmployeeID": random.randint(1, 50) # Assuming 50 employees
        })
    return tasks

def write_to_csv(tasks):
    with open('tasks.csv', mode='w', newline='') as csv_file:
        fieldnames = ["TaskID", "ProjectID", "TaskName", "Description", "DueDate", "Status", "AssignedToEmployeeID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for task in tasks:
            writer.writerow(task)

if __name__ == "__main__":
    tasks_data = generate_tasks()
    write_to_csv(tasks_data)
    print("Generated tasks.csv with 200 records.")
