
import csv
from faker import Faker
import random

fake = Faker()

def generate_interactions(num_interactions=200):
    interactions = []
    interaction_types = ["Call", "Email", "Meeting", "Demo"]
    for i in range(1, num_interactions + 1):
        customer_id = random.randint(1, 100) if random.random() > 0.5 else None # Some interactions might be with leads
        lead_id = random.randint(1, 100) if customer_id is None else None # If no customer, then it's a lead

        interactions.append({
            "InteractionID": i,
            "CustomerID": customer_id,
            "LeadID": lead_id,
            "InteractionDate": fake.date_time_this_year(),
            "InteractionType": random.choice(interaction_types),
            "Notes": fake.paragraph()
        })
    return interactions

def write_to_csv(interactions):
    with open('interactions.csv', mode='w', newline='') as csv_file:
        fieldnames = ["InteractionID", "CustomerID", "LeadID", "InteractionDate", "InteractionType", "Notes"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for interaction in interactions:
            writer.writerow(interaction)

if __name__ == "__main__":
    interactions_data = generate_interactions()
    write_to_csv(interactions_data)
    print("Generated interactions.csv with 200 records.")
