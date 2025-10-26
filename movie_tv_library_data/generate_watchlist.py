
import csv
from faker import Faker
import random

fake = Faker()

def generate_watchlist(num_watchlist_items=100):
    watchlist_items = []
    for i in range(1, num_watchlist_items + 1):
        movie_id = random.randint(1, 50) if random.random() > 0.5 else None
        tv_show_id = random.randint(1, 30) if movie_id is None else None

        watchlist_items.append({
            "WatchlistID": i,
            "UserID": random.randint(1, 20),  # Assuming 20 users
            "MovieID": movie_id,
            "TVShowID": tv_show_id,
            "AddedDate": fake.date_this_year()
        })
    return watchlist_items

def write_to_csv(watchlist_items):
    with open('watchlist.csv', mode='w', newline='') as csv_file:
        fieldnames = ["WatchlistID", "UserID", "MovieID", "TVShowID", "AddedDate"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for item in watchlist_items:
            writer.writerow(item)

if __name__ == "__main__":
    watchlist_data = generate_watchlist()
    write_to_csv(watchlist_data)
    print("Generated watchlist.csv with 100 records.")
