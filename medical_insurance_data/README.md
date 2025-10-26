
# Medical Insurance Database Schema

This document outlines the schema for a medical insurance database. This database is designed to manage patient information, appointments, billing, and insurance claims.

## Tables

The database consists of the following tables:

- **Patients**: Stores patient information.
- **Hospitals**: Stores information about hospitals.
- **Doctors**: Stores doctor information.
- **InsuranceProviders**: Stores information about insurance companies.
- **PatientPolicies**: Links patients to their insurance policies.
- **Appointments**: Manages patient appointments with doctors.
- **Billing**: Handles billing for appointments.
- **Claims**: Manages insurance claims.

### Patients

| Field       | Type    | Description              |
|-------------|---------|--------------------------|
| PatientID   | Integer | Primary Key              |
| FirstName   | Text    | Patient's first name     |
| LastName    | Text    | Patient's last name      |
| DateOfBirth | Date    | Patient's date of birth  |
| Gender      | Text    | Patient's gender         |
| Address     | Text    | Patient's address        |
| PhoneNumber | Text    | Patient's phone number   |
| Email       | Text    | Patient's email address  |

### Hospitals

| Field        | Type    | Description              |
|--------------|---------|--------------------------|
| HospitalID   | Integer | Primary Key              |
| HospitalName | Text    | Name of the hospital     |
| Address      | Text    | Hospital's address       |
| PhoneNumber  | Text    | Hospital's phone number  |

### Doctors

| Field       | Type    | Description              |
|-------------|---------|--------------------------|
| DoctorID    | Integer | Primary Key              |
| FirstName   | Text    | Doctor's first name      |
| LastName    | Text    | Doctor's last name       |
| Specialty   | Text    | Doctor's specialty       |
| PhoneNumber | Text    | Doctor's phone number    |
| Email       | Text    | Doctor's email address   |
| HospitalID  | Integer | Foreign Key to `Hospitals`|

### InsuranceProviders

| Field        | Type    | Description              |
|--------------|---------|--------------------------|
| ProviderID   | Integer | Primary Key              |
| ProviderName | Text    | Name of the provider     |
| Address      | Text    | Provider's address       |
| PhoneNumber  | Text    | Provider's phone number  |

### PatientPolicies

| Field           | Type    | Description                        |
|-----------------|---------|------------------------------------|
| PatientPolicyID | Integer | Primary Key                        |
| PatientID       | Integer | Foreign Key to `Patients`          |
| ProviderID      | Integer | Foreign Key to `InsuranceProviders`|
| PolicyNumber    | Text    | The policy number                  |
| ExpiryDate      | Date    | The policy's expiration date       |

### Appointments

| Field           | Type      | Description                        |
|-----------------|-----------|------------------------------------|
| AppointmentID   | Integer   | Primary Key                        |
| PatientID       | Integer   | Foreign Key to `Patients`          |
| DoctorID        | Integer   | Foreign Key to `Doctors`           |
| AppointmentDate | DateTime  | Date and time of the appointment   |
| ReasonForVisit  | Text      | Reason for the patient's visit     |

### Billing

| Field                 | Type    | Description                        |
|-----------------------|---------|------------------------------------|
| BillingID             | Integer | Primary Key                        |
| AppointmentID         | Integer | Foreign Key to `Appointments`      |
| TotalAmount           | Currency| Total amount for the service       |
| AmountPaidByInsurance | Currency| Amount paid by the insurance       |
| AmountPaidByPatient   | Currency| Amount paid by the patient         |

### Claims

| Field       | Type    | Description                        |
|-------------|---------|------------------------------------|
| ClaimID     | Integer | Primary Key                        |
| BillingID   | Integer | Foreign Key to `Billing`           |
| ClaimDate   | Date    | Date the claim was filed           |
| ClaimAmount | Currency| The amount claimed                 |
| ClaimStatus | Text    | Status of the claim (e.g., Pending, Approved, Rejected) |

## Relationships

- **Hospitals** and **Doctors**: One-to-Many.
- **Patients** and **PatientPolicies**: One-to-Many.
- **InsuranceProviders** and **PatientPolicies**: One-to-Many.
- **Patients** and **Appointments**: One-to-Many.
- **Doctors** and **Appointments**: One-to-Many.
- **Appointments** and **Billing**: One-to-One.
- **Billing** and **Claims**: One-to-Many.

## Queries

- **Patient's Appointments**: Get all appointments for a specific patient.
- **Doctor's Schedule**: Get all appointments for a specific doctor for a given day.
- **Patient's Billing History**: Get all billing records for a specific patient.
- **Claims Status**: Get all claims with a specific status (e.g., "Pending").

## Reports

- **Patient Medical History**: A report showing a patient's appointments, diagnoses, and treatments.
- **Hospital Patient Volume**: A report showing the number of patients treated at a hospital over a period of time.
- **Insurance Claim Summary**: A report summarizing the number and total amount of claims for each insurance provider.
- **Patient Invoices**: Generate invoices for patients showing the total amount due after insurance payments.
