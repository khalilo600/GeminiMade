
import csv
from faker import Faker
import random

fake = Faker()

def generate_leads(num_leads=100):
    leads = []
    statuses = ["New", "Contacted", "Qualified", "Unqualified"]
    for i in range(1, num_leads + 1):
        leads.append({
            "LeadID": i,
            "FirstName": fake.first_name(),
            "LastName": fake.last_name(),
            "Email": fake.email(),
            "PhoneNumber": fake.phone_number(),
            "Company": fake.company(),
            "Status": random.choice(statuses)
        })
    return leads

def write_to_csv(leads):
    with open('leads.csv', mode='w', newline='') as csv_file:
        fieldnames = ["LeadID", "FirstName", "LastName", "Email", "PhoneNumber", "Company", "Status"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for lead in leads:
            writer.writerow(lead)

if __name__ == "__main__":
    leads_data = generate_leads()
    write_to_csv(leads_data)
    print("Generated leads.csv with 100 records.")
