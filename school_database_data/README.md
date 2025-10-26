
# School Database Schema

This document outlines the schema for a simple school database. The database is designed to be inclusive and comprehensive, providing a solid foundation for managing school-related data.

## Tables

The database consists of the following tables:

- **Departments**: Stores information about academic departments.
- **Teachers**: Stores information about teachers.
- **Courses**: Stores information about courses offered by the school.
- **Students**: Stores information about students.
- **Enrollments**: Acts as a linking table between `Students` and `Courses`.
- **Grades**: Stores grades for each student's enrollment in a course.

### Departments

| Field         | Type    | Description                  |
|---------------|---------|------------------------------|
| DepartmentID  | Integer | Primary Key                  |
| DepartmentName| Text    | Name of the department       |

### Teachers

| Field         | Type    | Description                  |
|---------------|---------|------------------------------|
| TeacherID     | Integer | Primary Key                  |
| FirstName     | Text    | Teacher's first name         |
| LastName      | Text    | Teacher's last name          |
| Email         | Text    | Teacher's email address      |
| PhoneNumber   | Text    | Teacher's phone number       |
| DepartmentID  | Integer | Foreign Key to `Departments` |

### Courses

| Field             | Type    | Description                  |
|-------------------|---------|------------------------------|
| CourseID          | Integer | Primary Key                  |
| CourseName        | Text    | Name of the course           |
| CourseDescription | Text    | Detailed description         |
| Credits           | Integer | Number of credits            |
| DepartmentID      | Integer | Foreign Key to `Departments` |

### Students

| Field         | Type    | Description                  |
|---------------|---------|------------------------------|
| StudentID     | Integer | Primary Key                  |
| FirstName     | Text    | Student's first name         |
| LastName      | Text    | Student's last name          |
| Email         | Text    | Student's email address      |
| PhoneNumber   | Text    | Student's phone number       |
| DateOfBirth   | Date    | Student's date of birth      |
| Address       | Text    | Student's address            |
| Gender        | Text    | Student's gender identity    |
| Pronouns      | Text    | Student's preferred pronouns |

### Enrollments

| Field          | Type    | Description                  |
|----------------|---------|------------------------------|
| EnrollmentID   | Integer | Primary Key                  |
| StudentID      | Integer | Foreign Key to `Students`    |
| CourseID       | Integer | Foreign Key to `Courses`     |
| EnrollmentDate | Date    | Date of enrollment           |

### Grades

| Field       | Type    | Description                  |
|-------------|---------|------------------------------|
| GradeID     | Integer | Primary Key                  |
| EnrollmentID| Integer | Foreign Key to `Enrollments` |
| Grade       | Number  | The grade received           |
| DateOfGrade | Date    | Date the grade was issued    |

## Relationships

- **Departments** and **Teachers**: One-to-Many (one department can have many teachers).
- **Departments** and **Courses**: One-to-Many (one department can have many courses).
- **Students** and **Enrollments**: One-to-Many (one student can have many enrollments).
- **Courses** and **Enrollments**: One-to-Many (one course can have many enrollments).
- **Enrollments** and **Grades**: One-to-One (one enrollment has one final grade).

## Inclusivity

To ensure inclusivity, the `Students` table includes fields for `Gender` and `Pronouns`. This allows for a more accurate and respectful representation of student identities. When implementing the database, it is recommended to use dropdowns or lookup tables for these fields to ensure consistency and provide a predefined list of options.

## Queries

Here are some examples of queries you can create in Access:

- **Get all students in a specific course**: A query that joins `Students`, `Enrollments`, and `Courses` to list all students for a given `CourseName`.
- **Find all courses taught by a specific teacher**: This would require adding a `TeacherID` to the `Courses` table. Then, you could join `Teachers` and `Courses` to find all courses for a given `TeacherName`.
- **Calculate the average grade for a course**: A query that joins `Grades`, `Enrollments`, and `Courses` and uses the `AVG` function on the `Grade` field for a given `CourseName`.
- **List students with a GPA above a certain value**: A more complex query that would involve calculating the GPA for each student based on their grades and course credits.

## Reports

Here are some examples of reports you can create:

- **Student Report Card**: A report that shows a student's enrolled courses, the grades received, and the total credits earned.
- **Course Roster**: A report that lists all students enrolled in a specific course.
- **Department Overview**: A report that shows all the teachers and courses associated with a specific department.
- **Enrollment Statistics**: A report that shows the number of students enrolled in each course, which can be useful for resource allocation.
