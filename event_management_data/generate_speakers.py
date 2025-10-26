
import csv
from faker import Faker

fake = Faker()

def generate_speakers(num_speakers=30):
    speakers = []
    for i in range(1, num_speakers + 1):
        speakers.append({
            "SpeakerID": i,
            "FirstName": fake.first_name(),
            "LastName": fake.last_name(),
            "Email": fake.email(),
            "Bio": fake.paragraph(nb_sentences=2),
            "Company": fake.company()
        })
    return speakers

def write_to_csv(speakers):
    with open('speakers.csv', mode='w', newline='') as csv_file:
        fieldnames = ["SpeakerID", "FirstName", "LastName", "Email", "Bio", "Company"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for speaker in speakers:
            writer.writerow(speaker)

if __name__ == "__main__":
    speakers_data = generate_speakers()
    write_to_csv(speakers_data)
    print("Generated speakers.csv with 30 records.")
