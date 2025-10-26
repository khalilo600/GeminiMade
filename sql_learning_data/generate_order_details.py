
import csv
import random

def generate_order_details(num_records=200):
    order_details = []
    for i in range(1, num_records + 1):
        order_details.append({
            "OrderDetailID": i,
            "OrderID": random.randint(1, 100), # Assuming 100 orders
            "ProductID": random.randint(1, 50), # Assuming 50 products conceptually
            "Quantity": random.randint(1, 5),
            "UnitPrice": round(random.uniform(5, 100), 2)
        })
    return order_details

def write_to_csv(data):
    with open('order_details.csv', mode='w', newline='') as csv_file:
        fieldnames = ["OrderDetailID", "OrderID", "ProductID", "Quantity", "UnitPrice"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for record in data:
            writer.writerow(record)

if __name__ == "__main__":
    order_details_data = generate_order_details()
    write_to_csv(order_details_data)
    print("Generated order_details.csv with 200 records.")
