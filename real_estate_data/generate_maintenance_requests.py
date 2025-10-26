
import csv
from faker import Faker
import random

fake = Faker()

def generate_maintenance_requests(num_requests=50):
    requests = []
    statuses = ["Open", "In Progress", "Closed"]
    for i in range(1, num_requests + 1):
        request_date = fake.date_this_year()
        resolution_date = request_date if random.random() < 0.7 else None # Some requests are closed
        requests.append({
            "RequestID": i,
            "PropertyID": random.randint(1, 50),  # Assuming 50 properties
            "TenantID": random.randint(1, 50),   # Assuming 50 tenants
            "RequestDate": request_date,
            "Description": fake.sentence(nb_words=8),
            "Status": random.choice(statuses),
            "ResolutionDate": resolution_date
        })
    return requests

def write_to_csv(requests):
    with open('maintenance_requests.csv', mode='w', newline='') as csv_file:
        fieldnames = ["RequestID", "PropertyID", "TenantID", "RequestDate", "Description", "Status", "ResolutionDate"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for request in requests:
            writer.writerow(request)

if __name__ == "__main__":
    requests_data = generate_maintenance_requests()
    write_to_csv(requests_data)
    print("Generated maintenance_requests.csv with 50 records.")
