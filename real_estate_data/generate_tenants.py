
import csv
from faker import Faker

fake = Faker()

def generate_tenants(num_tenants=50):
    tenants = []
    for i in range(1, num_tenants + 1):
        tenants.append({
            "TenantID": i,
            "FirstName": fake.first_name(),
            "LastName": fake.last_name(),
            "Email": fake.email(),
            "PhoneNumber": fake.phone_number()
        })
    return tenants

def write_to_csv(tenants):
    with open('tenants.csv', mode='w', newline='') as csv_file:
        fieldnames = ["TenantID", "FirstName", "LastName", "Email", "PhoneNumber"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for tenant in tenants:
            writer.writerow(tenant)

if __name__ == "__main__":
    tenants_data = generate_tenants()
    write_to_csv(tenants_data)
    print("Generated tenants.csv with 50 records.")
