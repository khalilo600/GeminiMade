
import csv
from faker import Faker
import random

fake = Faker()

def generate_courses(num_courses=20):
    courses = []
    for i in range(1, num_courses + 1):
        courses.append({
            "CourseID": i,
            "CourseName": fake.catch_phrase(),
            "CourseDescription": fake.text(),
            "Credits": random.randint(1, 4),
            "DepartmentID": random.randint(1, 5)  # Assuming 5 departments
        })
    return courses

def write_to_csv(courses):
    with open('courses.csv', mode='w', newline='') as csv_file:
        fieldnames = ["CourseID", "CourseName", "CourseDescription", "Credits", "DepartmentID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for course in courses:
            writer.writerow(course)

if __name__ == "__main__":
    courses_data = generate_courses()
    write_to_csv(courses_data)
    print("Generated courses.csv with 20 records.")
