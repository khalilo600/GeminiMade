
import csv
from faker import Faker
import random

fake = Faker()

def generate_discounts(num_discounts=10):
    discounts = []
    discount_types = ["Percentage", "Fixed Amount"]
    for i in range(1, num_discounts + 1):
        start_date = fake.date_this_year()
        end_date = fake.date_between(start_date=start_date, end_date="+6M")
        discounts.append({
            "DiscountID": i,
            "DiscountName": fake.word().capitalize() + " Discount",
            "DiscountType": random.choice(discount_types),
            "Value": round(random.uniform(5, 50), 2),
            "StartDate": start_date,
            "EndDate": end_date
        })
    return discounts

def write_to_csv(discounts):
    with open('discounts.csv', mode='w', newline='') as csv_file:
        fieldnames = ["DiscountID", "DiscountName", "DiscountType", "Value", "StartDate", "EndDate"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for discount in discounts:
            writer.writerow(discount)

if __name__ == "__main__":
    discounts_data = generate_discounts()
    write_to_csv(discounts_data)
    print("Generated discounts.csv with 10 records.")
