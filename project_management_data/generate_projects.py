
import csv
from faker import Faker
import random

fake = Faker()

def generate_projects(num_projects=50):
    projects = []
    statuses = ["Planning", "In Progress", "Completed", "On Hold", "Cancelled"]
    for i in range(1, num_projects + 1):
        start_date = fake.date_this_year()
        end_date = fake.date_between(start_date=start_date, end_date="+1y")
        projects.append({
            "ProjectID": i,
            "ProjectName": fake.catch_phrase(),
            "Description": fake.paragraph(),
            "StartDate": start_date,
            "EndDate": end_date,
            "Status": random.choice(statuses)
        })
    return projects

def write_to_csv(projects):
    with open('projects.csv', mode='w', newline='') as csv_file:
        fieldnames = ["ProjectID", "ProjectName", "Description", "StartDate", "EndDate", "Status"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for project in projects:
            writer.writerow(project)

if __name__ == "__main__":
    projects_data = generate_projects()
    write_to_csv(projects_data)
    print("Generated projects.csv with 50 records.")
