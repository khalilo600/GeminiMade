
import csv

def generate_genres():
    genres = [
        {"GenreID": 1, "GenreName": "Pop"},
        {"GenreID": 2, "GenreName": "Rock"},
        {"GenreID": 3, "GenreName": "Hip Hop"},
        {"GenreID": 4, "GenreName": "Electronic"},
        {"GenreID": 5, "GenreName": "Classical"},
        {"GenreID": 6, "GenreName": "Jazz"},
        {"GenreID": 7, "GenreName": "Country"},
        {"GenreID": 8, "GenreName": "R&B"},
        {"GenreID": 9, "GenreName": "Indie"},
        {"GenreID": 10, "GenreName": "Metal"}
    ]
    return genres

def write_to_csv(genres):
    with open('genres.csv', mode='w', newline='') as csv_file:
        fieldnames = ["GenreID", "GenreName"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for genre in genres:
            writer.writerow(genre)

if __name__ == "__main__":
    genres_data = generate_genres()
    write_to_csv(genres_data)
    print("Generated genres.csv with 10 records.")
