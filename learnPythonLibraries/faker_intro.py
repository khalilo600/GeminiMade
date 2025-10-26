from faker import Faker
import random
from datetime import datetime, timedelta

print("--- Faker Introduction ---")

# 1. Basic Faker object creation
fake = Faker()
print("\n1. Basic Faker Examples (default locale - en_US usually):")
print(f"Name: {fake.name()}")
print(f"Address: {fake.address()}")
print(f"Email: {fake.email()}")
print(f"Phone Number: {fake.phone_number()}")
print(f"Text: {fake.text(max_nb_chars=50)}")
print(f"Company: {fake.company()}")
print(f"Job: {fake.job()}")
print(f"Country: {fake.country()}")
print(f"City: {fake.city()}")

# 2. Using different locales
fake_fr = Faker('fr_FR')
print("\n2. Faker Examples (French locale - fr_FR):")
print(f"Name (FR): {fake_fr.name()}")
print(f"Address (FR): {fake_fr.address()}")
print(f"Company (FR): {fake_fr.company()}")

# 3. Generating specific data types (dates, numbers)
print("\n3. Generating specific data types:")
print(f"Date between 2020 and 2023: {fake.date_between(start_date='-3y', end_date='today')}")
print(f"Date and Time between two specific dates: {fake.date_time_between(start_date=datetime(2022, 1, 1), end_date=datetime(2023, 12, 31))}")
print(f"Random digit: {fake.random_digit()}")
print(f"Random number (up to 1000): {fake.random_int(min=1, max=1000)}")

# 4. Generating lists of fake data (useful for DataFrames)
print("\n4. Generating lists of fake data:")
fake_names = [fake.name() for _ in range(3)]
fake_cities = [fake.city() for _ in range(3)]
print(f"List of names: {fake_names}")
print(f"List of cities: {fake_cities}")

# 5. Using specific providers directly
print("\n5. Using specific providers directly:")
print(f"Credit Card Number: {fake.credit_card_number()}")
print(f"License Plate: {fake.license_plate()}")

# 6. Customizing data generation (e.g., unique values)
print("\n6. Customizing data generation (unique emails):")
fake_unique = Faker()
unique_emails = [fake_unique.unique.email() for _ in range(3)]
print(f"Unique Emails: {unique_emails}")

# 7. Seeding for reproducible results
print("\n7. Seeding for reproducible results:")
Faker.seed(0) # Seed the generator
fake_seeded = Faker()
print(f"Seeded Name 1: {fake_seeded.name()}")
Faker.seed(0) # Re-seed with the same value
fake_seeded = Faker()
print(f"Seeded Name 2: {fake_seeded.name()}") # Will be the same as Seeded Name 1
