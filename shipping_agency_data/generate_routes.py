
import csv
from faker import Faker
import random

fake = Faker()

def generate_routes(num_routes=15):
    routes = []
    for i in range(1, num_routes + 1):
        routes.append({
            "RouteID": i,
            "Origin": fake.city(),
            "Destination": fake.city(),
            "Distance": random.randint(100, 5000)
        })
    return routes

def write_to_csv(routes):
    with open('routes.csv', mode='w', newline='') as csv_file:
        fieldnames = ["RouteID", "Origin", "Destination", "Distance"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for route in routes:
            writer.writerow(route)

if __name__ == "__main__":
    routes_data = generate_routes()
    write_to_csv(routes_data)
    print("Generated routes.csv with 15 records.")
