
import csv
from faker import Faker
import random

fake = Faker()

def generate_doctors(num_doctors=20):
    doctors = []
    specialties = ["Cardiology", "Dermatology", "Neurology", "Oncology", "Pediatrics", "Psychiatry", "General Practice"]
    for i in range(1, num_doctors + 1):
        doctors.append({
            "DoctorID": i,
            "FirstName": fake.first_name(),
            "LastName": fake.last_name(),
            "Specialty": random.choice(specialties),
            "PhoneNumber": fake.phone_number(),
            "Email": fake.email(),
            "HospitalID": random.randint(1, 10)  # Assuming 10 hospitals
        })
    return doctors

def write_to_csv(doctors):
    with open('doctors.csv', mode='w', newline='') as csv_file:
        fieldnames = ["DoctorID", "FirstName", "LastName", "Specialty", "PhoneNumber", "Email", "HospitalID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for doctor in doctors:
            writer.writerow(doctor)

if __name__ == "__main__":
    doctors_data = generate_doctors()
    write_to_csv(doctors_data)
    print("Generated doctors.csv with 20 records.")
