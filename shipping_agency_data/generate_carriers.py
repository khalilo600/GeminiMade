
import csv
from faker import Faker

fake = Faker()

def generate_carriers(num_carriers=10):
    carriers = []
    carrier_names = ["FedEx", "UPS", "DHL", "USPS", "TNT", "Maersk", "MSC", "CMA CGM", "Hapag-Lloyd", "Evergreen Marine"]
    for i in range(1, num_carriers + 1):
        carriers.append({
            "CarrierID": i,
            "CarrierName": carrier_names[i-1],
            "Address": fake.address(),
            "PhoneNumber": fake.phone_number()
        })
    return carriers

def write_to_csv(carriers):
    with open('carriers.csv', mode='w', newline='') as csv_file:
        fieldnames = ["CarrierID", "CarrierName", "Address", "PhoneNumber"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for carrier in carriers:
            writer.writerow(carrier)

if __name__ == "__main__":
    carriers_data = generate_carriers()
    write_to_csv(carriers_data)
    print("Generated carriers.csv with 10 records.")
