
import csv
from faker import Faker

fake = Faker()

def generate_warehouses(num_warehouses=5):
    warehouses = []
    for i in range(1, num_warehouses + 1):
        warehouses.append({
            "WarehouseID": i,
            "WarehouseName": "Warehouse " + fake.word().capitalize(),
            "Location": fake.city()
        })
    return warehouses

def write_to_csv(warehouses):
    with open('warehouses.csv', mode='w', newline='') as csv_file:
        fieldnames = ["WarehouseID", "WarehouseName", "Location"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for warehouse in warehouses:
            writer.writerow(warehouse)

if __name__ == "__main__":
    warehouses_data = generate_warehouses()
    write_to_csv(warehouses_data)
    print("Generated warehouses.csv with 5 records.")
