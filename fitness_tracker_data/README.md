
# Fitness Tracker Database Schema

This document outlines the schema for a Fitness Tracker database. This database is designed to help users log workouts, track progress, and manage fitness goals.

## Tables

The database consists of the following tables:

- **Users**: Stores user profiles for the fitness tracker.
- **Exercises**: Defines different types of exercises.
- **Workouts**: Logs individual workout sessions.
- **WorkoutExercises**: Details exercises performed within a workout session.
- **ProgressTracking**: Tracks metrics like weight, body fat percentage, etc.
- **Goals**: Sets and tracks fitness goals.

### Users

| Field       | Type    | Description              |
|-------------|---------|--------------------------|
| UserID      | Integer | Primary Key              |
| FirstName   | Text    | User's first name        |
| LastName    | Text    | User's last name         |
| Email       | Text    | User's email address     |
| DateOfBirth | Date    | User's date of birth     |
| Gender      | Text    | User's gender            |

### Exercises

| Field         | Type    | Description              |
|---------------|---------|--------------------------|
| ExerciseID    | Integer | Primary Key              |
| ExerciseName  | Text    | Name of the exercise     |
| Description   | Text    | Description of the exercise |
| Category      | Text    | Category (e.g., Cardio, Strength, Yoga) |

### Workouts

| Field           | Type     | Description              |
|-----------------|----------|--------------------------|
| WorkoutID       | Integer  | Primary Key              |
| UserID          | Integer  | Foreign Key to `Users`   |
| WorkoutDate     | Date     | Date of the workout      |
| DurationMinutes | Integer  | Duration of the workout in minutes |
| Notes           | Text     | Any notes about the workout |

### WorkoutExercises

| Field             | Type    | Description              |
|-------------------|---------|--------------------------|
| WorkoutExerciseID | Integer | Primary Key              |
| WorkoutID         | Integer | Foreign Key to `Workouts`|
| ExerciseID        | Integer | Foreign Key to `Exercises`|
| Sets              | Integer | Number of sets performed |
| Reps              | Integer | Number of repetitions per set |
| Weight            | Decimal | Weight used (e.g., kg, lbs) |
| DurationMinutes   | Integer | Duration for time-based exercises |

### ProgressTracking

| Field             | Type    | Description              |
|-------------------|---------|--------------------------|
| ProgressID        | Integer | Primary Key              |
| UserID            | Integer | Foreign Key to `Users`   |
| TrackingDate      | Date    | Date of the tracking record |
| WeightKg          | Decimal | User's weight in kilograms |
| BodyFatPercentage | Decimal | User's body fat percentage |
| Notes             | Text    | Any notes about the progress |

### Goals

| Field           | Type    | Description              |
|-----------------|---------|--------------------------|
| GoalID          | Integer | Primary Key              |
| UserID          | Integer | Foreign Key to `Users`   |
| GoalDescription | Text    | Description of the fitness goal |
| TargetDate      | Date    | Target date to achieve the goal |
| AchievedDate    | Date    | Date the goal was achieved |
| Status          | Text    | Status of the goal (e.g., Active, Achieved, Abandoned) |

## Relationships

- **Users** and **Workouts**: One-to-Many.
- **Users** and **ProgressTracking**: One-to-Many.
- **Users** and **Goals**: One-to-Many.
- **Workouts** and **WorkoutExercises**: One-to-Many.
- **Exercises** and **WorkoutExercises**: One-to-Many.

## Queries

- **User Workout History**: Get all workouts for a specific user.
- **Exercise Performance**: Track sets, reps, and weight for a specific exercise over time for a user.
- **Progress Over Time**: View a user's weight and body fat percentage changes over a period.
- **Active Goals**: List all active fitness goals for a user.

## Reports

- **Workout Summary Report**: A report summarizing a user's workouts over a period, including total duration and exercises performed.
- **Goal Achievement Report**: A report detailing the status and progress of each fitness goal.
- **Body Composition Trend Report**: A visual report (if data is exported to a tool) showing changes in weight and body fat over time.
- **Exercise Frequency Report**: A report showing how often each exercise is performed by a user.
