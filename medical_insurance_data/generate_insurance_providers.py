
import csv
from faker import Faker

fake = Faker()

def generate_insurance_providers(num_providers=5):
    providers = []
    for i in range(1, num_providers + 1):
        providers.append({
            "ProviderID": i,
            "ProviderName": fake.company() + " Insurance",
            "Address": fake.address(),
            "PhoneNumber": fake.phone_number()
        })
    return providers

def write_to_csv(providers):
    with open('insurance_providers.csv', mode='w', newline='') as csv_file:
        fieldnames = ["ProviderID", "ProviderName", "Address", "PhoneNumber"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for provider in providers:
            writer.writerow(provider)

if __name__ == "__main__":
    providers_data = generate_insurance_providers()
    write_to_csv(providers_data)
    print("Generated insurance_providers.csv with 5 records.")
