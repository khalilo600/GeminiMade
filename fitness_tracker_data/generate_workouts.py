
import csv
from faker import Faker
import random

fake = Faker()

def generate_workouts(num_workouts=100):
    workouts = []
    for i in range(1, num_workouts + 1):
        workouts.append({
            "WorkoutID": i,
            "UserID": random.randint(1, 20),  # Assuming 20 users
            "WorkoutDate": fake.date_this_year(),
            "DurationMinutes": random.randint(20, 120),
            "Notes": fake.sentence() if random.random() > 0.5 else "" # Optional notes
        })
    return workouts

def write_to_csv(workouts):
    with open('workouts.csv', mode='w', newline='') as csv_file:
        fieldnames = ["WorkoutID", "UserID", "WorkoutDate", "DurationMinutes", "Notes"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for workout in workouts:
            writer.writerow(workout)

if __name__ == "__main__":
    workouts_data = generate_workouts()
    write_to_csv(workouts_data)
    print("Generated workouts.csv with 100 records.")
