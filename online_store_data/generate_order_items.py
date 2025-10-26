
import csv
import random

def generate_order_items(num_order_items=200):
    order_items = []
    for i in range(1, num_order_items + 1):
        order_items.append({
            "OrderItemID": i,
            "OrderID": random.randint(1, 100),  # Assuming 100 orders
            "ProductID": random.randint(1, 100),  # Assuming 100 products
            "Quantity": random.randint(1, 5),
            "UnitPrice": round(random.uniform(5, 500), 2) # Price at the time of order
        })
    return order_items

def write_to_csv(order_items):
    with open('order_items.csv', mode='w', newline='') as csv_file:
        fieldnames = ["OrderItemID", "OrderID", "ProductID", "Quantity", "UnitPrice"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for item in order_items:
            writer.writerow(item)

if __name__ == "__main__":
    order_items_data = generate_order_items()
    write_to_csv(order_items_data)
    print("Generated order_items.csv with 200 records.")
