
import csv

def generate_genres():
    genres = [
        {"GenreID": 1, "GenreName": "Action"},
        {"GenreID": 2, "GenreName": "Comedy"},
        {"GenreID": 3, "GenreName": "Drama"},
        {"GenreID": 4, "GenreName": "Sci-Fi"},
        {"GenreID": 5, "GenreName": "Fantasy"},
        {"GenreID": 6, "GenreName": "Horror"},
        {"GenreID": 7, "GenreName": "Thriller"},
        {"GenreID": 8, "GenreName": "Animation"},
        {"GenreID": 9, "GenreName": "Documentary"},
        {"GenreID": 10, "GenreName": "Romance"}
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
