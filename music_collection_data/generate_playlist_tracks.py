
import csv
import random

def generate_playlist_tracks(num_records=200):
    playlist_tracks = []
    for i in range(1, num_records + 1):
        playlist_tracks.append({
            "PlaylistTrackID": i,
            "PlaylistID": random.randint(1, 40),  # Assuming 40 playlists
            "TrackID": random.randint(1, 500)   # Assuming 500 tracks
        })
    return playlist_tracks

def write_to_csv(playlist_tracks):
    with open('playlist_tracks.csv', mode='w', newline='') as csv_file:
        fieldnames = ["PlaylistTrackID", "PlaylistID", "TrackID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for record in playlist_tracks:
            writer.writerow(record)

if __name__ == "__main__":
    playlist_tracks_data = generate_playlist_tracks()
    write_to_csv(playlist_tracks_data)
    print("Generated playlist_tracks.csv with 200 records.")
