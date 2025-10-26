
import csv
from faker import Faker
import random

fake = Faker()

def generate_leases(num_leases=50):
    leases = []
    for i in range(1, num_leases + 1):
        start_date = fake.date_this_year()
        end_date = fake.date_between(start_date=start_date, end_date="+2y")
        leases.append({
            "LeaseID": i,
            "PropertyID": random.randint(1, 50),  # Assuming 50 properties
            "TenantID": random.randint(1, 50),   # Assuming 50 tenants
            "StartDate": start_date,
            "EndDate": end_date,
            "RentAmount": round(random.uniform(500, 3000), 2)
        })
    return leases

def write_to_csv(leases):
    with open('leases.csv', mode='w', newline='') as csv_file:
        fieldnames = ["LeaseID", "PropertyID", "TenantID", "StartDate", "EndDate", "RentAmount"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for lease in leases:
            writer.writerow(lease)

if __name__ == "__main__":
    leases_data = generate_leases()
    write_to_csv(leases_data)
    print("Generated leases.csv with 50 records.")
