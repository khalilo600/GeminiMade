
import csv
from faker import Faker
import random

fake = Faker()

def generate_teachers(num_teachers=15):
    teachers = []
    for i in range(1, num_teachers + 1):
        teachers.append({
            "TeacherID": i,
            "FirstName": fake.first_name(),
            "LastName": fake.last_name(),
            "Email": fake.email(),
            "PhoneNumber": fake.phone_number(),
            "DepartmentID": random.randint(1, 5)  # Assuming 5 departments
        })
    return teachers

def write_to_csv(teachers):
    with open('teachers.csv', mode='w', newline='') as csv_file:
        fieldnames = ["TeacherID", "FirstName", "LastName", "Email", "PhoneNumber", "DepartmentID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for teacher in teachers:
            writer.writerow(teacher)

if __name__ == "__main__":
    teachers_data = generate_teachers()
    write_to_csv(teachers_data)
    print("Generated teachers.csv with 15 records.")
