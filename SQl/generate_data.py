
import csv
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()

# Generate Departments
depts = []
for i in range(1, 1001):
    depts.append([i, fake.job()])

with open('departments.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['department_id', 'department_name'])
    writer.writerows(depts)

# Generate Employees
employees = []
for i in range(1, 1001):
    first_name = fake.first_name()
    last_name = fake.last_name()
    email = f'{first_name.lower()}.{last_name.lower()}@{fake.domain_name()}'
    hire_date = fake.date_between(start_date='-5y', end_date='today')
    job_title = fake.job()
    department_id = random.randint(1, 1000)
    employees.append([i, first_name, last_name, email, hire_date, job_title, department_id])

with open('employees.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['employee_id', 'first_name', 'last_name', 'email', 'hire_date', 'job_title', 'department_id'])
    writer.writerows(employees)

# Generate Projects
projects = []
for i in range(1, 1001):
    project_name = fake.bs()
    start_date = fake.date_between(start_date='-2y', end_date='today')
    end_date = start_date + timedelta(days=random.randint(30, 365))
    projects.append([i, project_name, start_date, end_date])

with open('projects.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['project_id', 'project_name', 'start_date', 'end_date'])
    writer.writerows(projects)

# Generate Employee Projects
employee_projects = []
for i in range(1, 1001):
    employee_id = random.randint(1, 1000)
    project_id = random.randint(1, 1000)
    # to avoid duplicate entries
    if [employee_id, project_id] not in employee_projects:
        employee_projects.append([employee_id, project_id])

with open('employee_projects.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['employee_id', 'project_id'])
    writer.writerows(employee_projects)

print('Successfully generated 1k rows for each table and saved them in CSV files.')
