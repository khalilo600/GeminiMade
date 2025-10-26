
import csv
import random
from faker import Faker

fake = Faker()

def generate_claims(num_claims=200):
    claims = []
    statuses = ["Pending", "Approved", "Rejected"]
    for i in range(1, num_claims + 1):
        claims.append({
            "ClaimID": i,
            "BillingID": i,  # Assuming one claim per billing record
            "ClaimDate": fake.date_this_year(),
            "ClaimAmount": round(random.uniform(50, 1000), 2),
            "ClaimStatus": random.choice(statuses)
        })
    return claims

def write_to_csv(claims):
    with open('claims.csv', mode='w', newline='') as csv_file:
        fieldnames = ["ClaimID", "BillingID", "ClaimDate", "ClaimAmount", "ClaimStatus"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for claim in claims:
            writer.writerow(claim)

if __name__ == "__main__":
    claims_data = generate_claims()
    write_to_csv(claims_data)
    print("Generated claims.csv with 200 records.")
