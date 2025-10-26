
import csv
from faker import Faker
import random

fake = Faker()

def generate_accounts(num_accounts=10):
    accounts = []
    account_types = ["Checking", "Savings", "Credit Card", "Investment"]
    currencies = ["USD", "EUR", "GBP"]
    for i in range(1, num_accounts + 1):
        accounts.append({
            "AccountID": i,
            "AccountName": fake.bank_country() + " " + fake.word().capitalize() + " Account",
            "AccountType": random.choice(account_types),
            "Balance": round(random.uniform(100, 100000), 2),
            "Currency": random.choice(currencies)
        })
    return accounts

def write_to_csv(accounts):
    with open('accounts.csv', mode='w', newline='') as csv_file:
        fieldnames = ["AccountID", "AccountName", "AccountType", "Balance", "Currency"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for account in accounts:
            writer.writerow(account)

if __name__ == "__main__":
    accounts_data = generate_accounts()
    write_to_csv(accounts_data)
    print("Generated accounts.csv with 10 records.")
