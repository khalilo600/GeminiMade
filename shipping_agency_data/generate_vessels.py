
import csv
from faker import Faker
import random

fake = Faker()

def generate_vessels(num_vessels=20):
    vessels = []
    vessel_types = ["Ship", "Plane", "Truck"]
    for i in range(1, num_vessels + 1):
        vessels.append({
            "VesselID": i,
            "VesselName": fake.word().capitalize() + " " + fake.word().capitalize(),
            "VesselType": random.choice(vessel_types),
            "CarrierID": random.randint(1, 10)  # Assuming 10 carriers
        })
    return vessels

def write_to_csv(vessels):
    with open('vessels.csv', mode='w', newline='') as csv_file:
        fieldnames = ["VesselID", "VesselName", "VesselType", "CarrierID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for vessel in vessels:
            writer.writerow(vessel)

if __name__ == "__main__":
    vessels_data = generate_vessels()
    write_to_csv(vessels_data)
    print("Generated vessels.csv with 20 records.")
