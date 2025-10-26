
import csv
import random

def generate_tv_show_actors(num_records=100):
    tv_show_actors = []
    for i in range(1, num_records + 1):
        tv_show_actors.append({
            "TVShowActorID": i,
            "TVShowID": random.randint(1, 30),  # Assuming 30 TV shows
            "ActorID": random.randint(1, 50)   # Assuming 50 actors
        })
    return tv_show_actors

def write_to_csv(tv_show_actors):
    with open('tv_show_actors.csv', mode='w', newline='') as csv_file:
        fieldnames = ["TVShowActorID", "TVShowID", "ActorID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for record in tv_show_actors:
            writer.writerow(record)

if __name__ == "__main__":
    tv_show_actors_data = generate_tv_show_actors()
    write_to_csv(tv_show_actors_data)
    print("Generated tv_show_actors.csv with 100 records.")
