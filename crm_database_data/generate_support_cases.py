
import csv
from faker import Faker
import random

fake = Faker()

def generate_support_cases(num_cases=50):
    cases = []
    statuses = ["Open", "In Progress", "Closed", "Pending Customer"]
    priorities = ["Low", "Medium", "High", "Critical"]
    for i in range(1, num_cases + 1):
        customer_id = random.randint(1, 100) if random.random() > 0.5 else None
        lead_id = random.randint(1, 100) if customer_id is None else None

        cases.append({
            "CaseID": i,
            "CustomerID": customer_id,
            "LeadID": lead_id,
            "Subject": fake.sentence(nb_words=5),
            "Description": fake.paragraph(),
            "Status": random.choice(statuses),
            "Priority": random.choice(priorities),
            "AssignedToEmployeeID": random.randint(1, 20) # Assuming 20 employees
        })
    return cases

def write_to_csv(cases):
    with open('support_cases.csv', mode='w', newline='') as csv_file:
        fieldnames = ["CaseID", "CustomerID", "LeadID", "Subject", "Description", "Status", "Priority", "AssignedToEmployeeID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for case in cases:
            writer.writerow(case)

if __name__ == "__main__":
    cases_data = generate_support_cases()
    write_to_csv(cases_data)
    print("Generated support_cases.csv with 50 records.")
