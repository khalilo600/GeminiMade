
import csv
from faker import Faker
import random

fake = Faker()

def generate_milestones(num_milestones=50):
    milestones = []
    statuses = ["Planned", "Achieved", "Delayed"]
    for i in range(1, num_milestones + 1):
        milestones.append({
            "MilestoneID": i,
            "ProjectID": random.randint(1, 50),  # Assuming 50 projects
            "MilestoneName": fake.sentence(nb_words=3),
            "DueDate": fake.date_between(start_date="-1y", end_date="+1y"),
            "Status": random.choice(statuses)
        })
    return milestones

def write_to_csv(milestones):
    with open('milestones.csv', mode='w', newline='') as csv_file:
        fieldnames = ["MilestoneID", "ProjectID", "MilestoneName", "DueDate", "Status"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for milestone in milestones:
            writer.writerow(milestone)

if __name__ == "__main__":
    milestones_data = generate_milestones()
    write_to_csv(milestones_data)
    print("Generated milestones.csv with 50 records.")
