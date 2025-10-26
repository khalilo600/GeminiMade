
import csv
from faker import Faker
import random

fake = Faker()

def generate_case_comments(num_comments=100):
    comments = []
    for i in range(1, num_comments + 1):
        comments.append({
            "CommentID": i,
            "CaseID": random.randint(1, 50),  # Assuming 50 support cases
            "CommentDate": fake.date_time_this_year(),
            "CommentText": fake.sentence(),
            "EmployeeID": random.randint(1, 20) # Assuming 20 employees
        })
    return comments

def write_to_csv(comments):
    with open('case_comments.csv', mode='w', newline='') as csv_file:
        fieldnames = ["CommentID", "CaseID", "CommentDate", "CommentText", "EmployeeID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for comment in comments:
            writer.writerow(comment)

if __name__ == "__main__":
    comments_data = generate_case_comments()
    write_to_csv(comments_data)
    print("Generated case_comments.csv with 100 records.")
