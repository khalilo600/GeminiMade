
import csv
from faker import Faker

fake = Faker()

def generate_owners(num_owners=20):
    owners = []
    for i in range(1, num_owners + 1):
        owners.append({
            "OwnerID": i,
            "FirstName": fake.first_name(),
            "LastName": fake.last_name(),
            "Email": fake.email(),
            "PhoneNumber": fake.phone_number()
        })
    return owners

def write_to_csv(owners):
    with open('owners.csv', mode='w', newline='') as csv_file:
        fieldnames = ["OwnerID", "FirstName", "LastName", "Email", "PhoneNumber"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for owner in owners:
            writer.writerow(owner)

if __name__ == "__main__":
    owners_data = generate_owners()
    write_to_csv(owners_data)
    print("Generated owners.csv with 20 records.")
