
import csv
import random
from faker import Faker

fake = Faker()

def generate_enrollments(num_enrollments=200):
    enrollments = []
    for i in range(1, num_enrollments + 1):
        enrollments.append({
            "EnrollmentID": i,
            "StudentID": random.randint(1, 100),  # Assuming 100 students
            "CourseID": random.randint(1, 20),   # Assuming 20 courses
            "EnrollmentDate": fake.date_this_year()
        })
    return enrollments

def write_to_csv(enrollments):
    with open('enrollments.csv', mode='w', newline='') as csv_file:
        fieldnames = ["EnrollmentID", "StudentID", "CourseID", "EnrollmentDate"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for enrollment in enrollments:
            writer.writerow(enrollment)

if __name__ == "__main__":
    enrollments_data = generate_enrollments()
    write_to_csv(enrollments_data)
    print("Generated enrollments.csv with 200 records.")
