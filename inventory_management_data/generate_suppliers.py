
import csv
from faker import Faker

fake = Faker()

def generate_suppliers(num_suppliers=10):
    suppliers = []
    for i in range(1, num_suppliers + 1):
        suppliers.append({
            "SupplierID": i,
            "SupplierName": fake.company(),
            "Address": fake.address(),
            "PhoneNumber": fake.phone_number()
        })
    return suppliers

def write_to_csv(suppliers):
    with open('suppliers.csv', mode='w', newline='') as csv_file:
        fieldnames = ["SupplierID", "SupplierName", "Address", "PhoneNumber"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for supplier in suppliers:
            writer.writerow(supplier)

if __name__ == "__main__":
    suppliers_data = generate_suppliers()
    write_to_csv(suppliers_data)
    print("Generated suppliers.csv with 10 records.")
