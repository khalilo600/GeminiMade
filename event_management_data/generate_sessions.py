
import csv
from faker import Faker
import random
from datetime import timedelta

fake = Faker()

def generate_sessions(num_sessions=50):
    sessions = []
    for i in range(1, num_sessions + 1):
        start_time = fake.date_time_this_year()
        end_time = start_time + timedelta(minutes=random.randint(30, 120))
        sessions.append({
            "SessionID": i,
            "EventID": random.randint(1, 20),  # Assuming 20 events
            "SpeakerID": random.randint(1, 30), # Assuming 30 speakers
            "SessionName": fake.catch_phrase(),
            "Description": fake.paragraph(nb_sentences=2),
            "StartTime": start_time,
            "EndTime": end_time
        })
    return sessions

def write_to_csv(sessions):
    with open('sessions.csv', mode='w', newline='') as csv_file:
        fieldnames = ["SessionID", "EventID", "SpeakerID", "SessionName", "Description", "StartTime", "EndTime"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for session in sessions:
            writer.writerow(session)

if __name__ == "__main__":
    sessions_data = generate_sessions()
    write_to_csv(sessions_data)
    print("Generated sessions.csv with 50 records.")
