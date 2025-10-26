
import csv
from faker import Faker
import random
from datetime import timedelta

fake = Faker()

def generate_episodes(num_episodes=200):
    episodes = []
    for i in range(1, num_episodes + 1):
        air_date = fake.date_this_decade()
        episodes.append({
            "EpisodeID": i,
            "TVShowID": random.randint(1, 30),  # Assuming 30 TV shows
            "SeasonNumber": random.randint(1, 10),
            "EpisodeNumber": random.randint(1, 20),
            "Title": fake.sentence(nb_words=4),
            "AirDate": air_date
        })
    return episodes

def write_to_csv(episodes):
    with open('episodes.csv', mode='w', newline='') as csv_file:
        fieldnames = ["EpisodeID", "TVShowID", "SeasonNumber", "EpisodeNumber", "Title", "AirDate"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for episode in episodes:
            writer.writerow(episode)

if __name__ == "__main__":
    episodes_data = generate_episodes()
    write_to_csv(episodes_data)
    print("Generated episodes.csv with 200 records.")
