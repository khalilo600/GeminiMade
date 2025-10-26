
import csv
from faker import Faker
import random

fake = Faker()

def generate_customers(num_records=1000):
    customers = []
    for i in range(1, num_records + 1):
        customers.append({
            "CustomerID": i,
            "FirstName": fake.first_name(),
            "LastName": fake.last_name(),
            "Email": fake.email(),
            "Phone": fake.phone_number(),
            "Address": fake.address(),
            "JoinDate": fake.date_between(start_date='-5y', end_date='today').strftime('%Y-%m-%d')
        })
    return customers

def write_to_csv(data):
    with open('customers.csv', mode='w', newline='') as csv_file:
        fieldnames = ["CustomerID", "FirstName", "LastName", "Email", "Phone", "Address", "JoinDate"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for record in data:
            writer.writerow(record)

if __name__ == "__main__":
    customers_data = generate_customers(num_records=1000)
    write_to_csv(customers_data)
    print("Generated customers.csv with 1000 records.")
