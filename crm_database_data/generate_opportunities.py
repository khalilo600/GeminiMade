
import csv
from faker import Faker
import random

fake = Faker()

def generate_opportunities(num_opportunities=100):
    opportunities = []
    stages = ["Prospecting", "Qualification", "Proposal", "Negotiation", "Closed Won", "Closed Lost"]
    for i in range(1, num_opportunities + 1):
        customer_id = random.randint(1, 100) if random.random() > 0.5 else None
        lead_id = random.randint(1, 100) if customer_id is None else None

        opportunities.append({
            "OpportunityID": i,
            "CustomerID": customer_id,
            "LeadID": lead_id,
            "OpportunityName": fake.catch_phrase(),
            "Stage": random.choice(stages),
            "Amount": round(random.uniform(1000, 100000), 2),
            "CloseDate": fake.future_date(end_date="+1y")
        })
    return opportunities

def write_to_csv(opportunities):
    with open('opportunities.csv', mode='w', newline='') as csv_file:
        fieldnames = ["OpportunityID", "CustomerID", "LeadID", "OpportunityName", "Stage", "Amount", "CloseDate"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for opportunity in opportunities:
            writer.writerow(opportunity)

if __name__ == "__main__":
    opportunities_data = generate_opportunities()
    write_to_csv(opportunities_data)
    print("Generated opportunities.csv with 100 records.")
