
import csv
from faker import Faker

fake = Faker()

def generate_directors(num_directors=20):
    directors = []
    for i in range(1, num_directors + 1):
        directors.append({
            "DirectorID": i,
            "FirstName": fake.first_name(),
            "LastName": fake.last_name(),
            "DateOfBirth": fake.date_of_birth(minimum_age=30, maximum_age=90)
        })
    return directors

def write_to_csv(directors):
    with open('directors.csv', mode='w', newline='') as csv_file:
        fieldnames = ["DirectorID", "FirstName", "LastName", "DateOfBirth"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for director in directors:
            writer.writerow(director)

if __name__ == "__main__":
    directors_data = generate_directors()
    write_to_csv(directors_data)
    print("Generated directors.csv with 20 records.")
