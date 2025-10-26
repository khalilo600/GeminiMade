# Public Health Data

This folder contains data related to public health, including persons, diseases, and health records.

## Files:

### `diseases.csv`
*   **Description:** A dimension table listing various diseases.
*   **Columns:**
    *   `DiseaseID`: Unique identifier for a disease (Primary Key)
    *   `DiseaseName`: Name of the disease
    *   `DiseaseType`: Category of the disease (e.g., Infectious, Chronic, Mental Health)

### `persons.csv`
*   **Description:** A dimension table representing individuals with demographic information.
*   **Columns:**
    *   `PersonID`: Unique identifier for a person (Primary Key)
    *   `AgeGroup`: Age range of the person
    *   `Gender`: Gender of the person
    *   `Ethnicity`: Ethnicity of the person
    *   `IncomeLevel`: Income level of the person
    *   `GeographyID`: Foreign Key linking to `csv_data/geography.csv`

### `health_records.csv`
*   **Description:** A fact table tracking individual health events and diagnoses.
*   **Columns:**
    *   `RecordID`: Unique identifier for a health record (Primary Key)
    *   `Date`: Date of the health record (Foreign Key linking to `csv_data/calendar.csv`'s `Date`)
    *   `PersonID`: Foreign Key linking to `persons.csv`
    *   `DiseaseID`: Foreign Key linking to `diseases.csv`
    *   `DiagnosisDate`: Date of diagnosis
    *   `Outcome`: Health outcome (e.g., Recovered, Hospitalized, Fatal)
    *   `VaccinationStatus`: Vaccination status of the person
