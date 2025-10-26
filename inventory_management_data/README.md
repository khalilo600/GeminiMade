
# Inventory Management System Database Schema

This document outlines the schema for an Inventory Management System database. This database is designed to track products, suppliers, stock levels, and customer orders, with added enterprise-level features for user management.

## Tables

The database consists of the following tables:

- **Products**: Stores information about each product.
- **Suppliers**: Stores information about the suppliers of the products.
- **Warehouses**: Stores information about the warehouses where products are stored.
- **Inventory**: Tracks the quantity of each product in each warehouse.
- **Orders**: Tracks customer orders.
- **OrderItems**: Details the products included in each order.
- **Users**: Stores user authentication and profile information.
- **Roles**: Defines different user roles within the system.
- **UserRoles**: Links users to their assigned roles.

### Products

| Field      | Type    | Description              |
|------------|---------|--------------------------|
| ProductID  | Integer | Primary Key              |
| ProductName| Text    | Name of the product      |
| Description| Text    | Product description      |
| Price      | Currency| Unit price of the product|
| SupplierID | Integer | Foreign Key to `Suppliers`|

### Suppliers

| Field        | Type    | Description              |
|--------------|---------|--------------------------|
| SupplierID   | Integer | Primary Key              |
| SupplierName | Text    | Name of the supplier     |
| Address      | Text    | Supplier's address       |
| PhoneNumber  | Text    | Supplier's phone number  |

### Warehouses

| Field        | Type    | Description              |
|--------------|---------|--------------------------|
| WarehouseID  | Integer | Primary Key              |
| WarehouseName| Text    | Name of the warehouse    |
| Location     | Text    | Location of the warehouse|

### Inventory

| Field       | Type    | Description              |
|-------------|---------|--------------------------|
| InventoryID | Integer | Primary Key              |
| ProductID   | Integer | Foreign Key to `Products`|
| WarehouseID | Integer | Foreign Key to `Warehouses`|
| Quantity    | Integer | Quantity of the product in the warehouse |

### Orders

| Field      | Type     | Description              |
|------------|----------|--------------------------|
| OrderID    | Integer  | Primary Key              |
| CustomerID | Integer  | Foreign Key to `Customers` (assuming a Customers table exists elsewhere or is implied) |
| OrderDate  | DateTime | Date and time of the order|
| Status     | Text     | Status of the order (e.g., Pending, Shipped, Delivered) |

### OrderItems

| Field       | Type     | Description              |
|-------------|----------|--------------------------|
| OrderItemID | Integer  | Primary Key              |
| OrderID     | Integer  | Foreign Key to `Orders`  |
| ProductID   | Integer  | Foreign Key to `Products`|
| Quantity    | Integer  | Quantity of the product in the order |
| UnitPrice   | Currency | Unit price at the time of order |

### Users

| Field        | Type     | Description              |
|--------------|----------|--------------------------|
| UserID       | Integer  | Primary Key              |
| Username     | Text     | Unique username          |
| Email        | Text     | User's email address     |
| PasswordHash | Text     | Hashed password          |
| CreatedAt    | DateTime | Date and time user was created |

### Roles

| Field    | Type    | Description              |
|----------|---------|--------------------------|
| RoleID   | Integer | Primary Key              |
| RoleName | Text    | Name of the role (e.g., Administrator, Warehouse Manager) |

### UserRoles

| Field      | Type    | Description              |
|------------|---------|--------------------------|
| UserRoleID | Integer | Primary Key              |
| UserID     | Integer | Foreign Key to `Users`   |
| RoleID     | Integer | Foreign Key to `Roles`   |

## Relationships

- **Suppliers** and **Products**: One-to-Many.
- **Products** and **Inventory**: One-to-Many.
- **Warehouses** and **Inventory**: One-to-Many.
- **Orders** and **OrderItems**: One-to-Many.
- **Products** and **OrderItems**: One-to-Many.
- **Users** and **UserRoles**: One-to-Many.
- **Roles** and **UserRoles**: One-to-Many.

## Queries

- **Stock Level by Product**: Get the total quantity of a specific product across all warehouses.
- **Products in a Warehouse**: List all products and their quantities in a particular warehouse.
- **Orders by Customer**: Retrieve all orders placed by a specific customer.
- **Order Details**: Get all items and their quantities for a specific order.
- **Users by Role**: List all users assigned to a specific role.
- **User Permissions**: Determine the roles and associated permissions for a given user.

## Reports

- **Low Stock Report**: Identify products with quantities below a certain threshold in any warehouse.
- **Supplier Product List**: A report listing all products supplied by each supplier.
- **Sales Report by Product**: Summarize the total quantity and revenue for each product sold over a period.
- **Warehouse Inventory Value**: Calculate the total monetary value of inventory in each warehouse.
- **User Access Report**: A report detailing each user and their assigned roles.
