
import csv
from faker import Faker
import random

fake = Faker()

def generate_user_accounts(num_accounts=15):
    user_accounts = []
    for i in range(1, num_accounts + 1):
        user_accounts.append({
            "AccountID": i,
            "Username": fake.user_name(),
            "Email": fake.email(),
            "PasswordHash": fake.sha256(), # Placeholder for hashed password
            "CreatedAt": fake.date_time_this_year()
        })
    return user_accounts

def write_to_csv(user_accounts):
    with open('user_accounts.csv', mode='w', newline='') as csv_file:
        fieldnames = ["AccountID", "Username", "Email", "PasswordHash", "CreatedAt"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for account in user_accounts:
            writer.writerow(account)

if __name__ == "__main__":
    user_accounts_data = generate_user_accounts()
    write_to_csv(user_accounts_data)
    print("Generated user_accounts.csv with 15 records.")
