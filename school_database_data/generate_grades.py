
import csv
import random
from faker import Faker

fake = Faker()

def generate_grades(num_grades=200):
    grades = []
    for i in range(1, num_grades + 1):
        grades.append({
            "GradeID": i,
            "EnrollmentID": i,  # Assuming one grade per enrollment
            "Grade": round(random.uniform(60, 100), 2),
            "DateOfGrade": fake.date_this_year()
        })
    return grades

def write_to_csv(grades):
    with open('grades.csv', mode='w', newline='') as csv_file:
        fieldnames = ["GradeID", "EnrollmentID", "Grade", "DateOfGrade"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for grade in grades:
            writer.writerow(grade)

if __name__ == "__main__":
    grades_data = generate_grades()
    write_to_csv(grades_data)
    print("Generated grades.csv with 200 records.")
