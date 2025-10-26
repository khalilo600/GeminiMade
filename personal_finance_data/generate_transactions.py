
import csv
from faker import Faker
import random

fake = Faker()

def generate_transactions(num_transactions=200):
    transactions = []
    transaction_types = ["Income", "Expense"]
    for i in range(1, num_transactions + 1):
        transactions.append({
            "TransactionID": i,
            "AccountID": random.randint(1, 10),  # Assuming 10 accounts
            "CategoryID": random.randint(1, 12), # Assuming 12 categories
            "TransactionDate": fake.date_this_year(),
            "Amount": round(random.uniform(5, 1000), 2),
            "TransactionType": random.choice(transaction_types),
            "Description": fake.sentence(nb_words=5)
        })
    return transactions

def write_to_csv(transactions):
    with open('transactions.csv', mode='w', newline='') as csv_file:
        fieldnames = ["TransactionID", "AccountID", "CategoryID", "TransactionDate", "Amount", "TransactionType", "Description"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for transaction in transactions:
            writer.writerow(transaction)

if __name__ == "__main__":
    transactions_data = generate_transactions()
    write_to_csv(transactions_data)
    print("Generated transactions.csv with 200 records.")
