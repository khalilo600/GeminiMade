
import csv
from faker import Faker

fake = Faker()

def generate_recipients(num_recipients=100):
    recipients = []
    for i in range(1, num_recipients + 1):
        recipients.append({
            "RecipientID": i,
            "FirstName": fake.first_name(),
            "LastName": fake.last_name(),
            "Address": fake.address(),
            "PhoneNumber": fake.phone_number()
        })
    return recipients

def write_to_csv(recipients):
    with open('recipients.csv', mode='w', newline='') as csv_file:
        fieldnames = ["RecipientID", "FirstName", "LastName", "Address", "PhoneNumber"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for recipient in recipients:
            writer.writerow(recipient)

if __name__ == "__main__":
    recipients_data = generate_recipients()
    write_to_csv(recipients_data)
    print("Generated recipients.csv with 100 records.")
