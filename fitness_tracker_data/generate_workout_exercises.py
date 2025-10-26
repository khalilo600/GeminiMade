
import csv
import random

def generate_workout_exercises(num_records=200):
    workout_exercises = []
    for i in range(1, num_records + 1):
        workout_exercises.append({
            "WorkoutExerciseID": i,
            "WorkoutID": random.randint(1, 100),  # Assuming 100 workouts
            "ExerciseID": random.randint(1, 10),   # Assuming 10 exercises
            "Sets": random.randint(1, 5) if random.random() > 0.3 else None, # Not all exercises have sets
            "Reps": random.randint(5, 20) if random.random() > 0.3 else None, # Not all exercises have reps
            "Weight": round(random.uniform(5, 100), 1) if random.random() > 0.5 else None, # Not all exercises have weight
            "DurationMinutes": random.randint(5, 60) if random.random() > 0.5 else None # For cardio exercises
        })
    return workout_exercises

def write_to_csv(workout_exercises):
    with open('workout_exercises.csv', mode='w', newline='') as csv_file:
        fieldnames = ["WorkoutExerciseID", "WorkoutID", "ExerciseID", "Sets", "Reps", "Weight", "DurationMinutes"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for record in workout_exercises:
            writer.writerow(record)

if __name__ == "__main__":
    workout_exercises_data = generate_workout_exercises()
    write_to_csv(workout_exercises_data)
    print("Generated workout_exercises.csv with 200 records.")
