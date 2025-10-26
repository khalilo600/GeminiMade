
import csv
import random

def generate_movie_actors(num_records=150):
    movie_actors = []
    for i in range(1, num_records + 1):
        movie_actors.append({
            "MovieActorID": i,
            "MovieID": random.randint(1, 50),  # Assuming 50 movies
            "ActorID": random.randint(1, 50)   # Assuming 50 actors
        })
    return movie_actors

def write_to_csv(movie_actors):
    with open('movie_actors.csv', mode='w', newline='') as csv_file:
        fieldnames = ["MovieActorID", "MovieID", "ActorID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for record in movie_actors:
            writer.writerow(record)

if __name__ == "__main__":
    movie_actors_data = generate_movie_actors()
    write_to_csv(movie_actors_data)
    print("Generated movie_actors.csv with 150 records.")
