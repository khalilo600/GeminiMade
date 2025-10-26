
import csv
from faker import Faker
import random

fake = Faker()

def generate_payments(num_payments=100):
    payments = []
    payment_methods = ["Credit Card", "PayPal", "Bank Transfer"]
    for i in range(1, num_payments + 1):
        payments.append({
            "PaymentID": i,
            "OrderID": i,  # Assuming one payment per order
            "PaymentDate": fake.date_time_this_year(),
            "Amount": round(random.uniform(10, 1000), 2),
            "PaymentMethod": random.choice(payment_methods)
        })
    return payments

def write_to_csv(payments):
    with open('payments.csv', mode='w', newline='') as csv_file:
        fieldnames = ["PaymentID", "OrderID", "PaymentDate", "Amount", "PaymentMethod"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for payment in payments:
            writer.writerow(payment)

if __name__ == "__main__":
    payments_data = generate_payments()
    write_to_csv(payments_data)
    print("Generated payments.csv with 100 records.")
