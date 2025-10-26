
import csv
from faker import Faker

fake = Faker()

def generate_hospitals(num_hospitals=10):
    hospitals = []
    for i in range(1, num_hospitals + 1):
        hospitals.append({
            "HospitalID": i,
            "HospitalName": fake.company() + " Hospital",
            "Address": fake.address(),
            "PhoneNumber": fake.phone_number()
        })
    return hospitals

def write_to_csv(hospitals):
    with open('hospitals.csv', mode='w', newline='') as csv_file:
        fieldnames = ["HospitalID", "HospitalName", "Address", "PhoneNumber"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for hospital in hospitals:
            writer.writerow(hospital)

if __name__ == "__main__":
    hospitals_data = generate_hospitals()
    write_to_csv(hospitals_data)
    print("Generated hospitals.csv with 10 records.")
