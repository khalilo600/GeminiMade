
import csv
from faker import Faker
import random

fake = Faker()

def generate_appointments(num_appointments=200):
    appointments = []
    for i in range(1, num_appointments + 1):
        appointments.append({
            "AppointmentID": i,
            "PatientID": random.randint(1, 100),  # Assuming 100 patients
            "DoctorID": random.randint(1, 20),   # Assuming 20 doctors
            "AppointmentDate": fake.date_time_this_year(),
            "ReasonForVisit": fake.sentence()
        })
    return appointments

def write_to_csv(appointments):
    with open('appointments.csv', mode='w', newline='') as csv_file:
        fieldnames = ["AppointmentID", "PatientID", "DoctorID", "AppointmentDate", "ReasonForVisit"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for appointment in appointments:
            writer.writerow(appointment)

if __name__ == "__main__":
    appointments_data = generate_appointments()
    write_to_csv(appointments_data)
    print("Generated appointments.csv with 200 records.")
