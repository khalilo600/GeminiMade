
import csv
from faker import Faker
import random

fake = Faker()

def generate_patient_policies(num_policies=100):
    policies = []
    for i in range(1, num_policies + 1):
        policies.append({
            "PatientPolicyID": i,
            "PatientID": i,  # Assuming each patient has one policy
            "ProviderID": random.randint(1, 5),  # Assuming 5 providers
            "PolicyNumber": fake.unique.random_number(digits=10),
            "ExpiryDate": fake.future_date(end_date="+5y")
        })
    return policies

def write_to_csv(policies):
    with open('patient_policies.csv', mode='w', newline='') as csv_file:
        fieldnames = ["PatientPolicyID", "PatientID", "ProviderID", "PolicyNumber", "ExpiryDate"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for policy in policies:
            writer.writerow(policy)

if __name__ == "__main__":
    policies_data = generate_patient_policies()
    write_to_csv(policies_data)
    print("Generated patient_policies.csv with 100 records.")
