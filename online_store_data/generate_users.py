
import csv
from faker import Faker
import random

fake = Faker()

def generate_users(num_users=50):
    users = []
    for i in range(1, num_users + 1):
        users.append({
            "UserID": i,
            "Username": fake.user_name(),
            "Email": fake.email(),
            "PasswordHash": fake.sha256(), # Placeholder for hashed password
            "CreatedAt": fake.date_time_this_year()
        })
    return users

def write_to_csv(users):
    with open('users.csv', mode='w', newline='') as csv_file:
        fieldnames = ["UserID", "Username", "Email", "PasswordHash", "CreatedAt"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for user in users:
            writer.writerow(user)

if __name__ == "__main__":
    users_data = generate_users()
    write_to_csv(users_data)
    print("Generated users.csv with 50 records.")
