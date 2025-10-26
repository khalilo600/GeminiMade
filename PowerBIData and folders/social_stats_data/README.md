# Social Statistics Data (Education & Employment)

This folder contains data related to social statistics, specifically focusing on education and employment.

## Files:

### `schools.csv`
*   **Description:** A dimension table listing educational institutions.
*   **Columns:**
    *   `SchoolID`: Unique identifier for a school (Primary Key)
    *   `SchoolName`: Name of the school
    *   `SchoolType`: Type of school (e.g., Primary, Secondary, University)
    *   `GeographyID`: Foreign Key linking to `csv_data/geography.csv`

### `enrollment.csv`
*   **Description:** A fact table tracking student enrollment records.
*   **Columns:**
    *   `EnrollmentID`: Unique identifier for an enrollment record (Primary Key)
    *   `Date`: Date of the enrollment record (Foreign Key linking to `csv_data/calendar.csv`'s `Date`)
    *   `PersonID`: Foreign Key linking to `public_health_data/persons.csv`
    *   `SchoolID`: Foreign Key linking to `schools.csv`
    *   `GradeLevel`: Grade level (for primary/secondary) or NaN
    *   `DegreeProgram`: Degree program (for university) or NaN
    *   `EnrollmentStatus`: Status of enrollment (e.g., Full-time, Part-time)
    *   `GPA`: Grade Point Average (for higher education) or NaN

### `companies.csv`
*   **Description:** A dimension table listing various companies/employers.
*   **Columns:**
    *   `CompanyID`: Unique identifier for a company (Primary Key)
    *   `CompanyName`: Name of the company
    *   `Industry`: Industry sector of the company
    *   `GeographyID`: Foreign Key linking to `csv_data/geography.csv`

### `employment_records.csv`
*   **Description:** A fact table tracking employment history for individuals.
*   **Columns:**
    *   `EmploymentID`: Unique identifier for an employment record (Primary Key)
    *   `StartDate`: Start date of employment (Foreign Key linking to `csv_data/calendar.csv`'s `Date`)
    *   `EndDate`: End date of employment (can be null for current employment)
    *   `PersonID`: Foreign Key linking to `public_health_data/persons.csv`
    *   `CompanyID`: Foreign Key linking to `companies.csv`
    *   `JobTitle`: Job title held
    *   `Salary`: Annual salary (simulated)
    *   `EmploymentStatus`: Status of employment (e.g., Full-time, Part-time, Unemployed)
