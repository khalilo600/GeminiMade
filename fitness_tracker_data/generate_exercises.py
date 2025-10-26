
import csv

def generate_exercises():
    exercises = [
        {"ExerciseID": 1, "ExerciseName": "Running", "Description": "Continuous running at a steady pace.", "Category": "Cardio"},
        {"ExerciseID": 2, "ExerciseName": "Cycling", "Description": "Riding a bicycle, indoor or outdoor.", "Category": "Cardio"},
        {"ExerciseID": 3, "ExerciseName": "Swimming", "Description": "Full body workout in water.", "Category": "Cardio"},
        {"ExerciseID": 4, "ExerciseName": "Push-ups", "Description": "Bodyweight exercise for chest and triceps.", "Category": "Strength"},
        {"ExerciseID": 5, "ExerciseName": "Squats", "Description": "Bodyweight exercise for legs and glutes.", "Category": "Strength"},
        {"ExerciseID": 6, "ExerciseName": "Deadlifts", "Description": "Compound exercise for back, legs, and core.", "Category": "Strength"},
        {"ExerciseID": 7, "ExerciseName": "Plank", "Description": "Core strengthening exercise.", "Category": "Core"},
        {"ExerciseID": 8, "ExerciseName": "Yoga", "Description": "Series of postures and breathing exercises.", "Category": "Flexibility"},
        {"ExerciseID": 9, "ExerciseName": "Pilates", "Description": "Focuses on core strength, flexibility, and posture.", "Category": "Flexibility"},
        {"ExerciseID": 10, "ExerciseName": "Burpees", "Description": "Full body explosive exercise.", "Category": "HIIT"}
    ]
    return exercises

def write_to_csv(exercises):
    with open('exercises.csv', mode='w', newline='') as csv_file:
        fieldnames = ["ExerciseID", "ExerciseName", "Description", "Category"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for exercise in exercises:
            writer.writerow(exercise)

if __name__ == "__main__":
    exercises_data = generate_exercises()
    write_to_csv(exercises_data)
    print("Generated exercises.csv with 10 records.")
