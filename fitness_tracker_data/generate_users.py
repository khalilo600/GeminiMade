
import csv
from faker import Faker
import random

fake = Faker()

def generate_users(num_users=20):
    users = []
    genders = ["Male", "Female", "Other"]
    for i in range(1, num_users + 1):
        users.append({
            "UserID": i,
            "FirstName": fake.first_name(),
            "LastName": fake.last_name(),
            "Email": fake.email(),
            "DateOfBirth": fake.date_of_birth(minimum_age=18, maximum_age=60),
            "Gender": random.choice(genders)
        })
    return users

def write_to_csv(users):
    with open('users.csv', mode='w', newline='') as csv_file:
        fieldnames = ["UserID", "FirstName", "LastName", "Email", "DateOfBirth", "Gender"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for user in users:
            writer.writerow(user)

if __name__ == "__main__":
    users_data = generate_users()
    write_to_csv(users_data)
    print("Generated users.csv with 20 records.")
