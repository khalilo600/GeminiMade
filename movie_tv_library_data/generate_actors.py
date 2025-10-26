
import csv
from faker import Faker

fake = Faker()

def generate_actors(num_actors=50):
    actors = []
    for i in range(1, num_actors + 1):
        actors.append({
            "ActorID": i,
            "FirstName": fake.first_name(),
            "LastName": fake.last_name(),
            "DateOfBirth": fake.date_of_birth(minimum_age=18, maximum_age=90)
        })
    return actors

def write_to_csv(actors):
    with open('actors.csv', mode='w', newline='') as csv_file:
        fieldnames = ["ActorID", "FirstName", "LastName", "DateOfBirth"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for actor in actors:
            writer.writerow(actor)

if __name__ == "__main__":
    actors_data = generate_actors()
    write_to_csv(actors_data)
    print("Generated actors.csv with 50 records.")
