
import csv
from faker import Faker
import random

fake = Faker()

def generate_students(num_students=100):
    students = []
    genders = ["Male", "Female", "Non-Binary", "Other"]
    pronouns = ["he/him", "she/her", "they/them", "other"]
    for i in range(1, num_students + 1):
        students.append({
            "StudentID": i,
            "FirstName": fake.first_name(),
            "LastName": fake.last_name(),
            "Email": fake.email(),
            "PhoneNumber": fake.phone_number(),
            "DateOfBirth": fake.date_of_birth(minimum_age=16, maximum_age=25),
            "Address": fake.address(),
            "Gender": random.choice(genders),
            "Pronouns": random.choice(pronouns)
        })
    return students

def write_to_csv(students):
    with open('students.csv', mode='w', newline='') as csv_file:
        fieldnames = ["StudentID", "FirstName", "LastName", "Email", "PhoneNumber", "DateOfBirth", "Address", "Gender", "Pronouns"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for student in students:
            writer.writerow(student)

if __name__ == "__main__":
    students_data = generate_students()
    write_to_csv(students_data)
    print("Generated students.csv with 100 records.")
