
import csv
from faker import Faker
import random

fake = Faker()

def generate_coupons(num_coupons=20):
    coupons = []
    for i in range(1, num_coupons + 1):
        coupons.append({
            "CouponID": i,
            "CouponCode": fake.unique.word().upper() + str(random.randint(100, 999)),
            "DiscountID": random.randint(1, 10),  # Assuming 10 discounts
            "UsageLimit": random.randint(1, 100),
            "TimesUsed": random.randint(0, 50),
            "ExpiryDate": fake.future_date(end_date="+1y")
        })
    return coupons

def write_to_csv(coupons):
    with open('coupons.csv', mode='w', newline='') as csv_file:
        fieldnames = ["CouponID", "CouponCode", "DiscountID", "UsageLimit", "TimesUsed", "ExpiryDate"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for coupon in coupons:
            writer.writerow(coupon)

if __name__ == "__main__":
    coupons_data = generate_coupons()
    write_to_csv(coupons_data)
    print("Generated coupons.csv with 20 records.")
