
import csv
from faker import Faker
import random

fake = Faker()

def generate_campaign_members(num_members=100):
    members = []
    statuses = ["Sent", "Opened", "Clicked", "Responded"]
    for i in range(1, num_members + 1):
        customer_id = random.randint(1, 100) if random.random() > 0.5 else None
        lead_id = random.randint(1, 100) if customer_id is None else None

        members.append({
            "CampaignMemberID": i,
            "CampaignID": random.randint(1, 20),  # Assuming 20 campaigns
            "CustomerID": customer_id,
            "LeadID": lead_id,
            "Status": random.choice(statuses)
        })
    return members

def write_to_csv(members):
    with open('campaign_members.csv', mode='w', newline='') as csv_file:
        fieldnames = ["CampaignMemberID", "CampaignID", "CustomerID", "LeadID", "Status"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for member in members:
            writer.writerow(member)

if __name__ == "__main__":
    members_data = generate_campaign_members()
    write_to_csv(members_data)
    print("Generated campaign_members.csv with 100 records.")
