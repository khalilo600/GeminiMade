
import csv
from faker import Faker

fake = Faker()

def generate_customers(num_customers=100):
    customers = []
    for i in range(1, num_customers + 1):
        customers.append({
            "CustomerID": i,
            "FirstName": fake.first_name(),
            "LastName": fake.last_name(),
            "Address": fake.address(),
            "PhoneNumber": fake.phone_number(),
            "Email": fake.email()
        })
    return customers

def write_to_csv(customers):
    with open('customers.csv', mode='w', newline='') as csv_file:
        fieldnames = ["CustomerID", "FirstName", "LastName", "Address", "PhoneNumber", "Email"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for customer in customers:
            writer.writerow(customer)

if __name__ == "__main__":
    customers_data = generate_customers()
    write_to_csv(customers_data)
    print("Generated customers.csv with 100 records.")
