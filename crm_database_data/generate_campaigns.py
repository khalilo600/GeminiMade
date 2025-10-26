
import csv
from faker import Faker
import random

fake = Faker()

def generate_campaigns(num_campaigns=20):
    campaigns = []
    statuses = ["Planned", "Active", "Completed", "Cancelled"]
    for i in range(1, num_campaigns + 1):
        start_date = fake.date_this_year()
        end_date = fake.date_between(start_date=start_date, end_date="+6M")
        campaigns.append({
            "CampaignID": i,
            "CampaignName": fake.catch_phrase() + " Campaign",
            "StartDate": start_date,
            "EndDate": end_date,
            "Budget": round(random.uniform(1000, 50000), 2),
            "Status": random.choice(statuses)
        })
    return campaigns

def write_to_csv(campaigns):
    with open('campaigns.csv', mode='w', newline='') as csv_file:
        fieldnames = ["CampaignID", "CampaignName", "StartDate", "EndDate", "Budget", "Status"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for campaign in campaigns:
            writer.writerow(campaign)

if __name__ == "__main__":
    campaigns_data = generate_campaigns()
    write_to_csv(campaigns_data)
    print("Generated campaigns.csv with 20 records.")
