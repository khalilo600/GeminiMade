
import csv
from faker import Faker

fake = Faker()

def generate_patients(num_patients=100):
    patients = []
    for i in range(1, num_patients + 1):
        patients.append({
            "PatientID": i,
            "FirstName": fake.first_name(),
            "LastName": fake.last_name(),
            "DateOfBirth": fake.date_of_birth(minimum_age=0, maximum_age=90),
            "Gender": fake.random_element(elements=('Male', 'Female', 'Other')),
            "Address": fake.address(),
            "PhoneNumber": fake.phone_number(),
            "Email": fake.email()
        })
    return patients

def write_to_csv(patients):
    with open('patients.csv', mode='w', newline='') as csv_file:
        fieldnames = ["PatientID", "FirstName", "LastName", "DateOfBirth", "Gender", "Address", "PhoneNumber", "Email"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for patient in patients:
            writer.writerow(patient)

if __name__ == "__main__":
    patients_data = generate_patients()
    write_to_csv(patients_data)
    print("Generated patients.csv with 100 records.")
