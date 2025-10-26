
import csv
import random

def generate_tv_show_genres(num_records=80):
    tv_show_genres = []
    for i in range(1, num_records + 1):
        tv_show_genres.append({
            "TVShowGenreID": i,
            "TVShowID": random.randint(1, 30),  # Assuming 30 TV shows
            "GenreID": random.randint(1, 10)   # Assuming 10 genres
        })
    return tv_show_genres

def write_to_csv(tv_show_genres):
    with open('tv_show_genres.csv', mode='w', newline='') as csv_file:
        fieldnames = ["TVShowGenreID", "TVShowID", "GenreID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for record in tv_show_genres:
            writer.writerow(record)

if __name__ == "__main__":
    tv_show_genres_data = generate_tv_show_genres()
    write_to_csv(tv_show_genres_data)
    print("Generated tv_show_genres.csv with 80 records.")
