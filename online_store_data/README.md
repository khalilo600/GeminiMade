
# Online Store Database Schema

This document outlines the schema for an Online Store database. This database is designed to manage products, customer orders, payments, and shipping, with added enterprise-level features for user management, product reviews, and promotional activities.

## Tables

The database consists of the following tables:

- **Customers**: Stores customer information.
- **Categories**: Organizes products into categories.
- **Products**: Stores product details.
- **Orders**: Tracks customer orders.
- **OrderItems**: Details the products included in each order.
- **Payments**: Tracks payment information for orders.
- **Shipping**: Tracks shipping details for orders.
- **Users**: Stores user authentication and profile information for store users.
- **Roles**: Defines different user roles within the store system.
- **UserRoles**: Links users to their assigned roles.
- **ProductReviews**: Stores customer reviews and ratings for products.
- **Discounts**: Manages promotional discounts.
- **Coupons**: Manages coupon codes.
- **Wishlists**: Allows customers to save products they are interested in.

### Customers

| Field       | Type    | Description              |
|-------------|---------|--------------------------|
| CustomerID  | Integer | Primary Key              |
| FirstName   | Text    | Customer's first name    |
| LastName    | Text    | Customer's last name     |
| Email       | Text    | Customer's email address |
| PhoneNumber | Text    | Customer's phone number  |
| Address     | Text    | Customer's address       |

### Categories

| Field        | Type    | Description              |
|--------------|---------|--------------------------|
| CategoryID   | Integer | Primary Key              |
| CategoryName | Text    | Name of the category     |

### Products

| Field       | Type     | Description              |
|-------------|----------|--------------------------|
| ProductID   | Integer  | Primary Key              |
| ProductName | Text     | Name of the product      |
| Description | Text     | Product description      |
| Price       | Currency | Unit price of the product|
| CategoryID  | Integer  | Foreign Key to `Categories`|

### Orders

| Field       | Type     | Description              |
|-------------|----------|--------------------------|
| OrderID     | Integer  | Primary Key              |
| CustomerID  | Integer  | Foreign Key to `Customers`|
| OrderDate   | DateTime | Date and time of the order|
| TotalAmount | Currency | Total amount of the order|
| Status      | Text     | Order status (e.g., Pending, Shipped, Delivered) |

### OrderItems

| Field       | Type     | Description              |
|-------------|----------|--------------------------|
| OrderItemID | Integer  | Primary Key              |
| OrderID     | Integer  | Foreign Key to `Orders`  |
| ProductID   | Integer  | Foreign Key to `Products`|
| Quantity    | Integer  | Quantity of the product in the order |
| UnitPrice   | Currency | Unit price at the time of order |

### Payments

| Field         | Type     | Description              |
|---------------|----------|--------------------------|
| PaymentID     | Integer  | Primary Key              |
| OrderID       | Integer  | Foreign Key to `Orders`  |
| PaymentDate   | DateTime | Date and time of payment |
| Amount        | Currency | Amount of payment        |
| PaymentMethod | Text     | Method of payment (e.g., Credit Card, PayPal) |

### Shipping

| Field           | Type     | Description              |
|-----------------|----------|--------------------------|
| ShippingID      | Integer  | Primary Key              |
| OrderID         | Integer  | Foreign Key to `Orders`  |
| ShippingAddress | Text     | Shipping address         |
| ShippingDate    | DateTime | Date of shipping         |
| DeliveryDate    | DateTime | Date of delivery         |
| Status          | Text     | Shipping status (e.g., Pending, Shipped, Delivered) |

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
| RoleName | Text    | Name of the role (e.g., Administrator, Customer, Editor) |

### UserRoles

| Field      | Type    | Description              |
|------------|---------|--------------------------|
| UserRoleID | Integer | Primary Key              |
| UserID     | Integer | Foreign Key to `Users`   |
| RoleID     | Integer | Foreign Key to `Roles`   |

### ProductReviews

| Field       | Type     | Description              |
|-------------|----------|--------------------------|
| ReviewID    | Integer  | Primary Key              |
| ProductID   | Integer  | Foreign Key to `Products`|
| CustomerID  | Integer  | Foreign Key to `Customers`|
| Rating      | Integer  | Rating (1-5 stars)       |
| Comment     | Text     | Review comment           |
| ReviewDate  | Date     | Date of the review       |

### Discounts

| Field        | Type     | Description              |
|--------------|----------|--------------------------|
| DiscountID   | Integer  | Primary Key              |
| DiscountName | Text     | Name of the discount     |
| DiscountType | Text     | Type (e.g., Percentage, Fixed Amount) |
| Value        | Currency | Value of the discount    |
| StartDate    | Date     | Start date of the discount |
| EndDate      | Date     | End date of the discount |

### Coupons

| Field       | Type     | Description              |
|-------------|----------|--------------------------|
| CouponID    | Integer  | Primary Key              |
| CouponCode  | Text     | Unique coupon code       |
| DiscountID  | Integer  | Foreign Key to `Discounts`|
| UsageLimit  | Integer  | Maximum times coupon can be used |
| TimesUsed   | Integer  | Number of times coupon has been used |
| ExpiryDate  | Date     | Expiry date of the coupon|

### Wishlists

| Field       | Type    | Description              |
|-------------|---------|--------------------------|
| WishlistID  | Integer | Primary Key              |
| CustomerID  | Integer | Foreign Key to `Customers`|
| ProductID   | Integer | Foreign Key to `Products`|
| AddedDate   | Date    | Date product was added to wishlist |

## Relationships

- **Customers** and **Orders**: One-to-Many.
- **Categories** and **Products**: One-to-Many.
- **Products** and **OrderItems**: One-to-Many.
- **Orders** and **OrderItems**: One-to-Many.
- **Orders** and **Payments**: One-to-One.
- **Orders** and **Shipping**: One-to-One.
- **Users** and **UserRoles**: One-to-Many.
- **Roles** and **UserRoles**: One-to-Many.
- **Products** and **ProductReviews**: One-to-Many.
- **Customers** and **ProductReviews**: One-to-Many.
- **Discounts** and **Coupons**: One-to-Many.
- **Customers** and **Wishlists**: One-to-Many.
- **Products** and **Wishlists**: One-to-Many.

## Queries

- **Customer Order History**: Get all orders for a specific customer.
- **Products in a Category**: List all products belonging to a particular category.
- **Order Details**: Retrieve all items, quantities, and prices for a specific order.
- **Pending Shipments**: Find all orders that have been paid but not yet shipped.
- **Users by Role**: List all users assigned to a specific role.
- **User Access Permissions**: Determine the roles and associated access levels for a given user.
- **Product Reviews**: Get all reviews for a specific product, including average rating.
- **Active Discounts/Coupons**: List all currently active discounts and coupons.
- **Customer Wishlist**: View all products on a specific customer's wishlist.

## Reports

- **Sales Report by Product**: Summarize the total quantity and revenue for each product sold over a period.
- **Customer Spending Report**: A report showing the total amount spent by each customer.
- **Order Status Report**: A summary of orders by their current status (e.g., Pending, Shipped, Delivered).
- **Shipping Performance Report**: Analyze delivery times and identify any shipping delays.
- **User Access Report**: A report detailing each user and their assigned roles.
- **Product Review Summary**: A report summarizing average ratings and number of reviews for each product.
- **Discount/Coupon Usage Report**: Track the usage and effectiveness of various discounts and coupons.
- **Popular Wishlist Items**: Identify products most frequently added to wishlists.
