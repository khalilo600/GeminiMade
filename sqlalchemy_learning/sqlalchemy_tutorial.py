import csv
import os
from datetime import datetime, date
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, Float, Date, ForeignKey, select, insert, update, delete, func, case, cast
from sqlalchemy.sql import text

# --- 1. Database Setup ---
# Using a file-based SQLite database. This will create 'sql_learning.db' in the same directory.
# The database will persist after the script finishes.
engine = create_engine('sqlite:///sql_learning.db')
metadata = MetaData()

# --- 2. Define Tables (SQLAlchemy Core) ---

# Departments Table
departments = Table('departments', metadata,
    Column('DepartmentID', Integer, primary_key=True),
    Column('DepartmentName', String, nullable=False)
)

# Employees Table
employees = Table('employees', metadata,
    Column('EmployeeID', Integer, primary_key=True),
    Column('FirstName', String, nullable=False),
    Column('LastName', String, nullable=False),
    Column('Email', String, unique=True, nullable=False),
    Column('HireDate', Date, nullable=False),
    Column('Salary', Float, nullable=False),
    Column('DepartmentID', Integer, ForeignKey('departments.DepartmentID'), nullable=False)
)

# Projects Table
projects = Table('projects', metadata,
    Column('ProjectID', Integer, primary_key=True),
    Column('ProjectName', String, nullable=False),
    Column('StartDate', Date, nullable=False),
    Column('EndDate', Date, nullable=False),
    Column('Budget', Float, nullable=False)
)

# EmployeeProjects (Linking Table)
employee_projects = Table('employee_projects', metadata,
    Column('AssignmentID', Integer, primary_key=True),
    Column('EmployeeID', Integer, ForeignKey('employees.EmployeeID'), nullable=False),
    Column('ProjectID', Integer, ForeignKey('projects.ProjectID'), nullable=False)
)

# Orders Table
orders = Table('orders', metadata,
    Column('OrderID', Integer, primary_key=True),
    Column('CustomerID', Integer, nullable=False), # Assuming CustomerID links to a conceptual Customers table
    Column('OrderDate', Date, nullable=False),
    Column('TotalAmount', Float, nullable=False)
)

# OrderDetails Table
order_details = Table('order_details', metadata,
    Column('OrderDetailID', Integer, primary_key=True),
    Column('OrderID', Integer, ForeignKey('orders.OrderID'), nullable=False),
    Column('ProductID', Integer, nullable=False), # Assuming ProductID links to a conceptual Products table
    Column('Quantity', Integer, nullable=False),
    Column('UnitPrice', Float, nullable=False)
)

# Create all tables in the database. If they exist, they will be dropped and recreated.
# This ensures a clean slate for each run.
metadata.drop_all(engine)
metadata.create_all(engine)

# --- 3. Helper Function to Load CSV Data ---
def load_csv_to_table(file_path, target_table, connection):
    print(f"Loading data from {file_path} into {target_table.name}...")
    data_to_insert = []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                processed_row = {}
                for col_name, value in row.items():
                    # Convert date strings to date objects
                    if col_name in target_table.columns and isinstance(target_table.columns[col_name].type, Date):
                        try:
                            processed_row[col_name] = datetime.strptime(value, '%Y-%m-%d').date()
                        except (ValueError, TypeError):
                            processed_row[col_name] = None # Handle invalid date format
                    # Convert numeric strings to appropriate types
                    elif col_name in target_table.columns and isinstance(target_table.columns[col_name].type, (Integer, Float)):
                        try:
                            if isinstance(target_table.columns[col_name].type, Integer):
                                processed_row[col_name] = int(float(value)) # Handle floats in CSV for Integer columns
                            else:
                                processed_row[col_name] = float(value)
                        except (ValueError, TypeError):
                            processed_row[col_name] = None # Handle invalid numeric format
                    else:
                        processed_row[col_name] = value
                data_to_insert.append(processed_row)
    except FileNotFoundError:
        print(f"Warning: CSV file not found at {file_path}. Skipping data load for {target_table.name}.")
        return

    if data_to_insert:
        connection.execute(insert(target_table).values(data_to_insert))
        connection.commit()
    print(f"Finished loading {len(data_to_insert)} records into {target_table.name}.")

# --- 4. Load Data from CSVs ---
# Adjust path to find the sql_learning_data directory
csv_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sql_learning_data')

with engine.connect() as connection:
    print("\n--- Loading Data from CSVs ---")
    load_csv_to_table(os.path.join(csv_dir, 'departments.csv'), departments, connection)
    load_csv_to_table(os.path.join(csv_dir, 'employees.csv'), employees, connection)
    load_csv_to_table(os.path.join(csv_dir, 'projects.csv'), projects, connection)
    load_csv_to_table(os.path.join(csv_dir, 'employee_projects.csv'), employee_projects, connection)
    load_csv_to_table(os.path.join(csv_dir, 'orders.csv'), orders, connection)
    load_csv_to_table(os.path.join(csv_dir, 'order_details.csv'), order_details, connection)

    print("\n--- Data Loading Complete. Starting SQL Operations with SQLAlchemy Core ---")

    # --- 5. Extensive SQLAlchemy Core Operations ---

    # --- SELECT Operations ---
    print("\n--- SELECT 5.1: All Employees (Basic Select) ---")
    stmt = select(employees)
    for row in connection.execute(stmt):
        print(row)

    print("\n--- SELECT 5.2: Employee FirstName, LastName, and Salary (WHERE Salary > 70000) ---")
    stmt = select(employees.c.FirstName, employees.c.LastName, employees.c.Salary).where(employees.c.Salary > 70000)
    for row in connection.execute(stmt):
        print(row)

    print("\n--- SELECT 5.3: Projects started in 2023 (WHERE StartDate BETWEEN) ---")
    stmt = select(projects.c.ProjectName, projects.c.StartDate).where(
        projects.c.StartDate.between(date(2023, 1, 1), date(2023, 12, 31))
    )
    for row in connection.execute(stmt):
        print(row)

    print("\n--- SELECT 5.4: Unique Last Names of Employees (DISTINCT) ---")
    stmt = select(employees.c.LastName.distinct())
    for row in connection.execute(stmt):
        print(row)

    print("\n--- SELECT 5.5: Top 5 Highest Paid Employees (ORDER BY, LIMIT) ---")
    stmt = select(employees.c.FirstName, employees.c.LastName, employees.c.Salary).order_by(employees.c.Salary.desc()).limit(5)
    for row in connection.execute(stmt):
        print(row)

    print("\n--- SELECT 5.6: Employees with their Department Names (INNER JOIN) ---")
    stmt = select(employees.c.FirstName, employees.c.LastName, departments.c.DepartmentName).join(departments)
    for row in connection.execute(stmt):
        print(row)

    print("\n--- SELECT 5.7: All Departments and their Employees (LEFT JOIN) ---")
    stmt = select(departments.c.DepartmentName, employees.c.FirstName, employees.c.LastName).outerjoin(employees)
    for row in connection.execute(stmt):
        print(row)

    print("\n--- SELECT 5.8: Projects and Assigned Employees (Multiple JOINs) ---")
    stmt = select(projects.c.ProjectName, employees.c.FirstName, employees.c.LastName).
        join(employee_projects, projects.c.ProjectID == employee_projects.c.ProjectID).
        join(employees, employee_projects.c.EmployeeID == employees.c.EmployeeID)
    for row in connection.execute(stmt):
        print(row)

    print("\n--- SELECT 5.9: Count of employees in each department (GROUP BY, COUNT) ---")
    stmt = select(departments.c.DepartmentName, func.count(employees.c.EmployeeID).label('NumberOfEmployees')).
        outerjoin(employees).
        group_by(departments.c.DepartmentName)
    for row in connection.execute(stmt):
        print(row)

    print("\n--- SELECT 5.10: Total Salary per Department (GROUP BY, SUM) ---")
    stmt = select(departments.c.DepartmentName, func.sum(employees.c.Salary).label('TotalSalary')).
        join(employees).
        group_by(departments.c.DepartmentName)
    for row in connection.execute(stmt):
        print(row)

    print("\n--- SELECT 5.11: Departments with more than 2 employees (GROUP BY, HAVING) ---")
    stmt = select(departments.c.DepartmentName, func.count(employees.c.EmployeeID).label('NumberOfEmployees')).
        join(employees).
        group_by(departments.c.DepartmentName).
        having(func.count(employees.c.EmployeeID) > 2)
    for row in connection.execute(stmt):
        print(row)

    print("\n--- SELECT 5.12: Employees who work on more than 1 project (Subquery with IN) ---")
    subquery = select(employee_projects.c.EmployeeID).
        group_by(employee_projects.c.EmployeeID).
        having(func.count(employee_projects.c.ProjectID) > 1).subquery()
    stmt = select(employees.c.FirstName, employees.c.LastName).where(employees.c.EmployeeID.in_(subquery))
    for row in connection.execute(stmt):
        print(row)

    print("\n--- SELECT 5.13: Departments with no employees (Subquery with NOT IN) ---")
    stmt = select(departments.c.DepartmentName).where(
        departments.c.DepartmentID.notin_(select(employees.c.DepartmentID))
    )
    for row in connection.execute(stmt):
        print(row)

    print("\n--- SELECT 5.14: Calculate Order Total from Order Details (Subquery in SELECT) ---")
    # This demonstrates a scalar subquery in the select list
    order_total_subquery = select(func.sum(order_details.c.Quantity * order_details.c.UnitPrice)).
        where(order_details.c.OrderID == orders.c.OrderID).
        scalar_subquery()
    stmt = select(orders.c.OrderID, orders.c.OrderDate, order_total_subquery.label("CalculatedTotal"))
    for row in connection.execute(stmt):
        print(row)

    print("\n--- SELECT 5.15: Employees with a 'Seniority Level' (CASE Expression) ---")
    stmt = select(
        employees.c.FirstName,
        employees.c.LastName,
        employees.c.HireDate,
        case(
            (employees.c.HireDate < date(2018, 1, 1), 'Senior'),
            (employees.c.HireDate < date(2021, 1, 1), 'Mid-Level'),
            else_='Junior'
        ).label('SeniorityLevel')
    ).order_by(employees.c.HireDate)
    for row in connection.execute(stmt):
        print(row)

    # --- INSERT Operations ---
    print("\n--- INSERT 5.16: New Department ---")
    new_department = {"DepartmentID": 6, "DepartmentName": "Research & Development"}
    connection.execute(insert(departments).values(new_department))
    connection.commit()
    print("New department 'Research & Development' added.")
    stmt = select(departments).where(departments.c.DepartmentID == 6)
    print(connection.execute(stmt).fetchone())

    print("\n--- INSERT 5.17: Multiple New Employees ---")
    new_employees_data = [
        {"EmployeeID": 101, "FirstName": "Alice", "LastName": "Smith", "Email": "alice.s@example.com", "HireDate": date(2023, 1, 15), "Salary": 65000.00, "DepartmentID": 1},
        {"EmployeeID": 102, "FirstName": "Bob", "LastName": "Johnson", "Email": "bob.j@example.com", "HireDate": date(2023, 2, 20), "Salary": 72000.00, "DepartmentID": 3}
    ]
    connection.execute(insert(employees).values(new_employees_data))
    connection.commit()
    print("Multiple new employees added.")
    stmt = select(employees).where(employees.c.EmployeeID.in_([101, 102]))
    for row in connection.execute(stmt):
        print(row)

    # --- UPDATE Operations ---
    print("\n--- UPDATE 5.18: Increase Salary for Employees in Sales (DepartmentID 1) ---")
    # First, find the DepartmentID for 'Sales'
    sales_dept_id_stmt = select(departments.c.DepartmentID).where(departments.c.DepartmentName == 'Sales')
    sales_dept_id = connection.execute(sales_dept_id_stmt).scalar_one_or_none()

    if sales_dept_id:
        connection.execute(
            update(employees).
            where(employees.c.DepartmentID == sales_dept_id).
            values(Salary=employees.c.Salary * 1.10) # Increase by 10%
        )
        connection.commit()
        print(f"Salaries for employees in Sales (DepartmentID {sales_dept_id}) increased by 10%.")
        stmt = select(employees.c.FirstName, employees.c.LastName, employees.c.Salary).where(employees.c.DepartmentID == sales_dept_id)
        for row in connection.execute(stmt):
            print(row)
    else:
        print("Sales department not found.")

    print("\n--- UPDATE 5.19: Update Project EndDate for a specific project ---")
    connection.execute(
        update(projects).
        where(projects.c.ProjectID == 5).
        values(EndDate=date(2024, 12, 31))
    )
    connection.commit()
    print("ProjectID 5 EndDate updated to 2024-12-31.")
    stmt = select(projects).where(projects.c.ProjectID == 5)
    print(connection.execute(stmt).fetchone())

    # --- DELETE Operations ---
    print("\n--- DELETE 5.20: A Project (ProjectID 1) ---")
    # Note: Deleting a project might require deleting related employee_projects first due to foreign key constraints.
    # For simplicity, we'll delete from employee_projects first.
    connection.execute(delete(employee_projects).where(employee_projects.c.ProjectID == 1))
    connection.execute(delete(projects).where(projects.c.ProjectID == 1))
    connection.commit()
    print("Project with ProjectID 1 and its assignments deleted.")
    stmt = select(projects).where(projects.c.ProjectID == 1)
    print(connection.execute(stmt).fetchone()) # Should be None

    print("\n--- DELETE 5.21: Employees with Salary less than 45000 ---")
    connection.execute(delete(employees).where(employees.c.Salary < 45000))
    connection.commit()
    print("Employees with salary less than 45000 deleted.")
    stmt = select(employees.c.FirstName, employees.c.LastName, employees.c.Salary).where(employees.c.Salary < 45000)
    for row in connection.execute(stmt):
        print(row) # Should be empty

    print("\n--- All SQLAlchemy Core operations demonstrated ---")