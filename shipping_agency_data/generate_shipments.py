
import csv
from faker import Faker
import random
from datetime import timedelta

fake = Faker()

def generate_shipments(num_shipments=200):
    shipments = []
    statuses = ["In Transit", "Delivered", "Delayed", "Pending"]
    for i in range(1, num_shipments + 1):
        shipment_date = fake.date_time_this_year()
        expected_delivery_date = shipment_date + timedelta(days=random.randint(1, 15))
        actual_delivery_date = expected_delivery_date if random.random() < 0.8 else None # 80% chance of being delivered on time
        shipments.append({
            "ShipmentID": i,
            "CustomerID": random.randint(1, 100),
            "RecipientID": random.randint(1, 100),
            "VesselID": random.randint(1, 20),
            "RouteID": random.randint(1, 15),
            "EmployeeID": random.randint(1, 50),
            "ShipmentDate": shipment_date,
            "ExpectedDeliveryDate": expected_delivery_date,
            "ActualDeliveryDate": actual_delivery_date,
            "Status": random.choice(statuses),
            "Weight": round(random.uniform(1, 1000), 2)
        })
    return shipments

def write_to_csv(shipments):
    with open('shipments.csv', mode='w', newline='') as csv_file:
        fieldnames = ["ShipmentID", "CustomerID", "RecipientID", "VesselID", "RouteID", "EmployeeID", "ShipmentDate", "ExpectedDeliveryDate", "ActualDeliveryDate", "Status", "Weight"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for shipment in shipments:
            writer.writerow(shipment)

if __name__ == "__main__":
    shipments_data = generate_shipments()
    write_to_csv(shipments_data)
    print("Generated shipments.csv with 200 records.")
