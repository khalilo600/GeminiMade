
import csv
from faker import Faker
import random

fake = Faker()

def generate_goals(num_goals=20):
    goals = []
    statuses = ["In Progress", "Achieved", "Cancelled"]
    for i in range(1, num_goals + 1):
        target_amount = round(random.uniform(1000, 50000), 2)
        current_amount = round(random.uniform(0, target_amount), 2)
        goals.append({
            "GoalID": i,
            "GoalName": fake.sentence(nb_words=3),
            "TargetAmount": target_amount,
            "CurrentAmount": current_amount,
            "TargetDate": fake.future_date(end_date="+2y"),
            "Status": random.choice(statuses)
        })
    return goals

def write_to_csv(goals):
    with open('goals.csv', mode='w', newline='') as csv_file:
        fieldnames = ["GoalID", "GoalName", "TargetAmount", "CurrentAmount", "TargetDate", "Status"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for goal in goals:
            writer.writerow(goal)

if __name__ == "__main__":
    goals_data = generate_goals()
    write_to_csv(goals_data)
    print("Generated goals.csv with 20 records.")
