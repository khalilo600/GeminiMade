
import csv
from faker import Faker
import random

fake = Faker()

def generate_goals(num_goals=20):
    goals = []
    statuses = ["Active", "Achieved", "Abandoned"]
    for i in range(1, num_goals + 1):
        target_date = fake.future_date(end_date="+1y")
        achieved_date = target_date if random.random() < 0.3 else None # Some goals are achieved
        goals.append({
            "GoalID": i,
            "UserID": random.randint(1, 20),  # Assuming 20 users
            "GoalDescription": fake.sentence(nb_words=5),
            "TargetDate": target_date,
            "AchievedDate": achieved_date,
            "Status": random.choice(statuses)
        })
    return goals

def write_to_csv(goals):
    with open('goals.csv', mode='w', newline='') as csv_file:
        fieldnames = ["GoalID", "UserID", "GoalDescription", "TargetDate", "AchievedDate", "Status"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for goal in goals:
            writer.writerow(goal)

if __name__ == "__main__":
    goals_data = generate_goals()
    write_to_csv(goals_data)
    print("Generated goals.csv with 20 records.")
