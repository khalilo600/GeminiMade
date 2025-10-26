
import csv
from faker import Faker
import random

fake = Faker()

def generate_properties(num_properties=50):
    properties = []
    property_types = ["House", "Apartment", "Condo", "Townhouse"]
    for i in range(1, num_properties + 1):
        properties.append({
            "PropertyID": i,
            "Address": fake.street_address(),
            "City": fake.city(),
            "State": fake.state_abbr(),
            "ZipCode": fake.postcode(),
            "PropertyType": random.choice(property_types),
            "Bedrooms": random.randint(1, 5),
            "Bathrooms": random.randint(1, 4),
            "SquareFootage": random.randint(500, 5000),
            "OwnerID": random.randint(1, 20)  # Assuming 20 owners
        })
    return properties

def write_to_csv(properties):
    with open('properties.csv', mode='w', newline='') as csv_file:
        fieldnames = ["PropertyID", "Address", "City", "State", "ZipCode", "PropertyType", "Bedrooms", "Bathrooms", "SquareFootage", "OwnerID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for prop in properties:
            writer.writerow(prop)

if __name__ == "__main__":
    properties_data = generate_properties()
    write_to_csv(properties_data)
    print("Generated properties.csv with 50 records.")
