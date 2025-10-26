
# Real Estate Management Database Schema

This document outlines the schema for a Real Estate Management database. This database is designed to track properties, owners, tenants, leases, payments, and maintenance requests.

## Tables

The database consists of the following tables:

- **Properties**: Stores information about properties (houses, apartments, etc.).
- **Owners**: Stores information about property owners.
- **Tenants**: Stores information about tenants.
- **Leases**: Tracks lease agreements between owners/properties and tenants.
- **Payments**: Tracks rent payments.
- **MaintenanceRequests**: Tracks maintenance issues for properties.

### Properties

| Field         | Type    | Description              |
|---------------|---------|--------------------------|
| PropertyID    | Integer | Primary Key              |
| Address       | Text    | Property address         |
| City          | Text    | City of the property     |
| State         | Text    | State of the property    |
| ZipCode       | Text    | Zip code of the property |
| PropertyType  | Text    | Type of property (e.g., House, Apartment) |
| Bedrooms      | Integer | Number of bedrooms       |
| Bathrooms     | Integer | Number of bathrooms      |
| SquareFootage | Integer | Square footage of the property |
| OwnerID       | Integer | Foreign Key to `Owners`  |

### Owners

| Field       | Type    | Description              |
|-------------|---------|--------------------------|
| OwnerID     | Integer | Primary Key              |
| FirstName   | Text    | Owner's first name       |
| LastName    | Text    | Owner's last name        |
| Email       | Text    | Owner's email address    |
| PhoneNumber | Text    | Owner's phone number     |

### Tenants

| Field       | Type    | Description              |
|-------------|---------|--------------------------|
| TenantID    | Integer | Primary Key              |
| FirstName   | Text    | Tenant's first name      |
| LastName    | Text    | Tenant's last name       |
| Email       | Text    | Tenant's email address   |
| PhoneNumber | Text    | Tenant's phone number    |

### Leases

| Field        | Type     | Description              |
|--------------|----------|--------------------------|
| LeaseID      | Integer  | Primary Key              |
| PropertyID   | Integer  | Foreign Key to `Properties`|
| TenantID     | Integer  | Foreign Key to `Tenants` |
| StartDate    | Date     | Lease start date         |
| EndDate      | Date     | Lease end date           |
| RentAmount   | Currency | Monthly rent amount      |

### Payments

| Field         | Type     | Description              |
|---------------|----------|--------------------------|
| PaymentID     | Integer  | Primary Key              |
| LeaseID       | Integer  | Foreign Key to `Leases`  |
| PaymentDate   | Date     | Date of payment          |
| Amount        | Currency | Amount paid              |
| PaymentStatus | Text     | Status of payment (e.g., Paid, Pending, Overdue) |

### MaintenanceRequests

| Field          | Type     | Description              |
|----------------|----------|--------------------------|
| RequestID      | Integer  | Primary Key              |
| PropertyID     | Integer  | Foreign Key to `Properties`|
| TenantID       | Integer  | Foreign Key to `Tenants` |
| RequestDate    | Date     | Date of request          |
| Description    | Text     | Description of the issue |
| Status         | Text     | Status of the request (e.g., Open, In Progress, Closed) |
| ResolutionDate | Date     | Date of resolution       |

## Relationships

- **Owners** and **Properties**: One-to-Many.
- **Properties** and **Leases**: One-to-Many.
- **Tenants** and **Leases**: One-to-Many.
- **Leases** and **Payments**: One-to-Many.
- **Properties** and **MaintenanceRequests**: One-to-Many.
- **Tenants** and **MaintenanceRequests**: One-to-Many.

## Queries

- **Properties by Owner**: List all properties owned by a specific owner.
- **Tenant's Lease Details**: Get the current lease details for a specific tenant.
- **Overdue Payments**: Find all rent payments that are overdue.
- **Open Maintenance Requests**: List all maintenance requests that are currently open or in progress.

## Reports

- **Property Portfolio Report**: A report summarizing all properties, their owners, and current lease status.
- **Tenant Directory**: A report listing all tenants with their contact information and associated properties.
- **Monthly Rent Roll**: A report detailing all rent payments due and received for a given month.
- **Maintenance Activity Report**: A report summarizing maintenance requests by property, status, and resolution time.
