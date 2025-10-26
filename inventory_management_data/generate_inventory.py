
import csv
import random

def generate_inventory(num_inventory_records=100):
    inventory = []
    for i in range(1, num_inventory_records + 1):
        inventory.append({
            "InventoryID": i,
            "ProductID": random.randint(1, 50),  # Assuming 50 products
            "WarehouseID": random.randint(1, 5),  # Assuming 5 warehouses
            "Quantity": random.randint(0, 1000)
        })
    return inventory

def write_to_csv(inventory):
    with open('inventory.csv', mode='w', newline='') as csv_file:
        fieldnames = ["InventoryID", "ProductID", "WarehouseID", "Quantity"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for record in inventory:
            writer.writerow(record)

if __name__ == "__main__":
    inventory_data = generate_inventory()
    write_to_csv(inventory_data)
    print("Generated inventory.csv with 100 records.")
