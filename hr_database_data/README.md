
# Human Resources (HR) Database Schema

This document outlines the schema for a Human Resources (HR) database. This database is designed to manage employee information, departments, positions, salaries, performance reviews, and benefits, with added enterprise-level features for user access management.

## Tables

The database consists of the following tables:

- **Employees**: Stores core employee information.
- **Departments**: Stores information about company departments.
- **Positions**: Stores information about job positions.
- **Salaries**: Tracks employee salaries.
- **PerformanceReviews**: Tracks employee performance reviews.
- **Benefits**: Tracks employee benefits.
- **UserAccounts**: Stores user authentication and profile information for HR system users.
- **AccessRoles**: Defines different access roles within the HR system.
- **UserAccessRoles**: Links user accounts to their assigned access roles.

### Employees

| Field        | Type     | Description              |
|--------------|----------|--------------------------|
| EmployeeID   | Integer  | Primary Key              |
| FirstName    | Text     | Employee's first name    |
| LastName     | Text     | Employee's last name     |
| Email        | Text     | Employee's email address |
| PhoneNumber  | Text     | Employee's phone number  |
| HireDate     | Date     | Date of hire             |
| DepartmentID | Integer  | Foreign Key to `Departments`|
| PositionID   | Integer  | Foreign Key to `Positions`|

### Departments

| Field         | Type    | Description              |
|---------------|---------|--------------------------|
| DepartmentID  | Integer | Primary Key              |
| DepartmentName| Text    | Name of the department   |

### Positions

| Field         | Type    | Description              |
|---------------|---------|--------------------------|
| PositionID    | Integer | Primary Key              |
| PositionTitle | Text    | Title of the position    |
| DepartmentID  | Integer | Foreign Key to `Departments`|

### Salaries

| Field         | Type     | Description              |
|---------------|----------|--------------------------|
| SalaryID      | Integer  | Primary Key              |
| EmployeeID    | Integer  | Foreign Key to `Employees`|
| Amount        | Currency | Salary amount            |
| EffectiveDate | Date     | Date salary became effective |
| EndDate       | Date     | Date salary ended (if applicable) |

### PerformanceReviews

| Field        | Type     | Description              |
|--------------|----------|--------------------------|
| ReviewID     | Integer  | Primary Key              |
| EmployeeID   | Integer  | Foreign Key to `Employees`|
| ReviewDate   | Date     | Date of the review       |
| ReviewerID   | Integer  | EmployeeID of the reviewer (Foreign Key to `Employees`)|
| Rating       | Integer  | Performance rating (e.g., 1-5) |
| Comments     | Text     | Review comments          |

### Benefits

| Field          | Type     | Description              |
|----------------|----------|--------------------------|
| BenefitID      | Integer  | Primary Key              |
| EmployeeID     | Integer  | Foreign Key to `Employees`|
| BenefitType    | Text     | Type of benefit (e.g., Health Insurance, 401K) |
| EnrollmentDate | Date     | Date of enrollment       |
| Status         | Text     | Enrollment status (e.g., Enrolled, Waived) |

### UserAccounts

| Field        | Type     | Description              |
|--------------|----------|--------------------------|
| AccountID    | Integer  | Primary Key              |
| Username     | Text     | Unique username          |
| Email        | Text     | User's email address     |
| PasswordHash | Text     | Hashed password          |
| CreatedAt    | DateTime | Date and time account was created |

### AccessRoles

| Field    | Type    | Description              |
|----------|---------|--------------------------|
| RoleID   | Integer | Primary Key              |
| RoleName | Text    | Name of the access role (e.g., HR Administrator, Recruiter) |

### UserAccessRoles

| Field            | Type    | Description              |
|------------------|---------|--------------------------|
| UserAccessRoleID | Integer | Primary Key              |
| AccountID        | Integer | Foreign Key to `UserAccounts`|
| RoleID           | Integer | Foreign Key to `AccessRoles`|

## Relationships

- **Departments** and **Employees**: One-to-Many.
- **Positions** and **Employees**: One-to-Many.
- **Employees** and **Salaries**: One-to-Many (an employee can have multiple salary records over time).
- **Employees** and **PerformanceReviews**: One-to-Many.
- **Employees** and **Benefits**: One-to-Many.
- **Employees** and **PerformanceReviews** (ReviewerID): Self-referencing (an employee can review other employees).
- **UserAccounts** and **UserAccessRoles**: One-to-Many.
- **AccessRoles** and **UserAccessRoles**: One-to-Many.

## Queries

- **Employee Directory**: List all employees with their department and position.
- **Employee Salary History**: Get all salary records for a specific employee.
- **Department Headcount**: Count the number of employees in each department.
- **Employees with Pending Reviews**: List employees whose last performance review was more than a year ago.
- **HR System Users by Role**: List all user accounts assigned to a specific HR access role.
- **User Access Permissions**: Determine the roles and associated access levels for a given HR system user.

## Reports

- **Employee Contact List**: A report with names, phone numbers, and emails of all employees.
- **Department Roster**: A report listing all employees within a specific department.
- **Salary Distribution Report**: A report showing the average salary per department or position.
- **Benefits Enrollment Summary**: A report summarizing the number of employees enrolled in each benefit type.
- **HR System User Audit**: A report detailing each HR system user and their assigned access roles.
