
# Shipping Agency Database Schema

This document outlines the schema for a shipping agency database. This database is designed to manage customers, shipments, carriers, and invoices.

## Tables

The database consists of the following tables:

- **Customers**: Stores customer information.
- **Recipients**: Stores recipient information.
- **Carriers**: Stores information about shipping carriers.
- **Vessels**: Stores information about vessels (ships, planes, trucks).
- **Routes**: Stores information about shipping routes.
- **Employees**: Stores employee information.
- **Shipments**: The core table for tracking shipments.
- **Invoices**: Manages invoices for shipments.

### Customers

| Field       | Type    | Description              |
|-------------|---------|--------------------------|
| CustomerID  | Integer | Primary Key              |
| FirstName   | Text    | Customer's first name    |
| LastName    | Text    | Customer's last name     |
| Address     | Text    | Customer's address       |
| PhoneNumber | Text    | Customer's phone number  |
| Email       | Text    | Customer's email address |

### Recipients

| Field       | Type    | Description              |
|-------------|---------|--------------------------|
| RecipientID | Integer | Primary Key              |
| FirstName   | Text    | Recipient's first name   |
| LastName    | Text    | Recipient's last name    |
| Address     | Text    | Recipient's address      |
| PhoneNumber | Text    | Recipient's phone number |

### Carriers

| Field       | Type    | Description              |
|-------------|---------|--------------------------|
| CarrierID   | Integer | Primary Key              |
| CarrierName | Text    | Name of the carrier      |
| Address     | Text    | Carrier's address        |
| PhoneNumber | Text    | Carrier's phone number   |

### Vessels

| Field      | Type    | Description              |
|------------|---------|--------------------------|
| VesselID   | Integer | Primary Key              |
| VesselName | Text    | Name of the vessel       |
| VesselType | Text    | Type of vessel (e.g., Ship, Plane, Truck) |
| CarrierID  | Integer | Foreign Key to `Carriers`|

### Routes

| Field       | Type    | Description              |
|-------------|---------|--------------------------|
| RouteID     | Integer | Primary Key              |
| Origin      | Text    | Origin of the route      |
| Destination | Text    | Destination of the route |
| Distance    | Integer | Distance in miles/km     |

### Employees

| Field       | Type    | Description              |
|-------------|---------|--------------------------|
| EmployeeID  | Integer | Primary Key              |
| FirstName   | Text    | Employee's first name    |
| LastName    | Text    | Employee's last name     |
| JobTitle    | Text    | Employee's job title     |
| PhoneNumber | Text    | Employee's phone number  |
| Email       | Text    | Employee's email address |

### Shipments

| Field                | Type      | Description                        |
|----------------------|-----------|------------------------------------|
| ShipmentID           | Integer   | Primary Key                        |
| CustomerID           | Integer   | Foreign Key to `Customers`         |
| RecipientID          | Integer   | Foreign Key to `Recipients`        |
| VesselID             | Integer   | Foreign Key to `Vessels`           |
| RouteID              | Integer   | Foreign Key to `Routes`            |
| EmployeeID           | Integer   | Foreign Key to `Employees`         |
| ShipmentDate         | DateTime  | Date and time of the shipment      |
| ExpectedDeliveryDate | DateTime  | Expected delivery date             |
| ActualDeliveryDate   | DateTime  | Actual delivery date               |
| Status               | Text      | Status of the shipment (e.g., In Transit, Delivered) |
| Weight               | Number    | Weight of the shipment in lbs/kg   |

### Invoices

| Field         | Type     | Description                        |
|---------------|----------|------------------------------------|
| InvoiceID     | Integer  | Primary Key                        |
| ShipmentID    | Integer  | Foreign Key to `Shipments`         |
| InvoiceDate   | Date     | Date the invoice was issued        |
| TotalAmount   | Currency | Total amount of the invoice        |
| PaymentStatus | Text     | Status of the payment (e.g., Paid, Unpaid) |

## Relationships

- **Customers** and **Shipments**: One-to-Many.
- **Recipients** and **Shipments**: One-to-Many.
- **Carriers** and **Vessels**: One-to-Many.
- **Vessels** and **Shipments**: One-to-Many.
- **Routes** and **Shipments**: One-to-Many.
- **Employees** and **Shipments**: One-to-Many.
- **Shipments** and **Invoices**: One-to-One.

## Queries

- **Track a Shipment**: Get the status and location of a specific shipment.
- **Customer's Shipment History**: Get all shipments for a specific customer.
- **Carrier's Performance**: Get the number of on-time and delayed shipments for each carrier.
- **Employee's Shipments**: Get all shipments managed by a specific employee.

## Reports

- **Shipment Manifest**: A report for a specific vessel showing all shipments on board.
- **Customer Invoice**: Generate an invoice for a customer for a specific shipment.
- **Monthly Revenue Report**: A report summarizing the total revenue from shipments for a given month.
- **Employee Performance Report**: A report showing the number of shipments handled by each employee and their on-time delivery rate.
