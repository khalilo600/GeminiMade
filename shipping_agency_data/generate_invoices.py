
import csv
from faker import Faker
import random

fake = Faker()

def generate_invoices(num_invoices=200):
    invoices = []
    payment_statuses = ["Paid", "Unpaid", "Pending"]
    for i in range(1, num_invoices + 1):
        invoices.append({
            "InvoiceID": i,
            "ShipmentID": i,  # Assuming one invoice per shipment
            "InvoiceDate": fake.date_this_year(),
            "TotalAmount": round(random.uniform(50, 5000), 2),
            "PaymentStatus": random.choice(payment_statuses)
        })
    return invoices

def write_to_csv(invoices):
    with open('invoices.csv', mode='w', newline='') as csv_file:
        fieldnames = ["InvoiceID", "ShipmentID", "InvoiceDate", "TotalAmount", "PaymentStatus"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for invoice in invoices:
            writer.writerow(invoice)

if __name__ == "__main__":
    invoices_data = generate_invoices()
    write_to_csv(invoices_data)
    print("Generated invoices.csv with 200 records.")
