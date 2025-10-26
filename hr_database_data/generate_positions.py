
import csv
from faker import Faker
import random

fake = Faker()

def generate_positions(num_positions=10):
    positions = []
    position_titles = [
        "Software Engineer", "Project Manager", "HR Specialist", "Sales Representative",
        "Marketing Coordinator", "Financial Analyst", "Data Scientist", "UX Designer",
        "Customer Support", "Operations Manager"
    ]
    for i in range(1, num_positions + 1):
        positions.append({
            "PositionID": i,
            "PositionTitle": position_titles[i-1],
            "DepartmentID": random.randint(1, 5)  # Assuming 5 departments
        })
    return positions

def write_to_csv(positions):
    with open('positions.csv', mode='w', newline='') as csv_file:
        fieldnames = ["PositionID", "PositionTitle", "DepartmentID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for position in positions:
            writer.writerow(position)

if __name__ == "__main__":
    positions_data = generate_positions()
    write_to_csv(positions_data)
    print("Generated positions.csv with 10 records.")
