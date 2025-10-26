
# Project Management System Database Schema

This document outlines the schema for a Project Management System database. This database is designed to organize projects, tasks, team members, and track progress.

## Tables

The database consists of the following tables:

- **Projects**: Stores core project information.
- **Tasks**: Stores individual tasks within projects.
- **Employees**: Stores information about team members.
- **Assignments**: Links employees to tasks.
- **Dependencies**: Tracks task dependencies.
- **Milestones**: Tracks key project milestones.

### Projects

| Field       | Type     | Description              |
|-------------|----------|--------------------------|
| ProjectID   | Integer  | Primary Key              |
| ProjectName | Text     | Name of the project      |
| Description | Text     | Project description      |
| StartDate   | Date     | Project start date       |
| EndDate     | Date     | Project end date         |
| Status      | Text     | Project status (e.g., Planning, In Progress, Completed) |

### Tasks

| Field                | Type     | Description              |
|----------------------|----------|--------------------------|
| TaskID               | Integer  | Primary Key              |
| ProjectID            | Integer  | Foreign Key to `Projects`|
| TaskName             | Text     | Name of the task         |
| Description          | Text     | Task description         |
| DueDate              | Date     | Task due date            |
| Status               | Text     | Task status (e.g., To Do, In Progress, Done) |
| AssignedToEmployeeID | Integer  | Foreign Key to `Employees`|

### Employees

| Field       | Type    | Description              |
|-------------|---------|--------------------------|
| EmployeeID  | Integer | Primary Key              |
| FirstName   | Text    | Employee's first name    |
| LastName    | Text    | Employee's last name     |
| Email       | Text    | Employee's email address |
| Role        | Text    | Employee's role (e.g., Project Manager, Developer) |

### Assignments

| Field        | Type    | Description              |
|--------------|---------|--------------------------|
| AssignmentID | Integer | Primary Key              |
| TaskID       | Integer | Foreign Key to `Tasks`   |
| EmployeeID   | Integer | Foreign Key to `Employees`|

### Dependencies

| Field           | Type    | Description              |
|-----------------|---------|--------------------------|
| DependencyID    | Integer | Primary Key              |
| TaskID          | Integer | Foreign Key to `Tasks` (the task that depends) |
| DependsOnTaskID | Integer | Foreign Key to `Tasks` (the task it depends on) |

### Milestones

| Field        | Type    | Description              |
|--------------|---------|--------------------------|
| MilestoneID  | Integer | Primary Key              |
| ProjectID    | Integer | Foreign Key to `Projects`|
| MilestoneName| Text    | Name of the milestone    |
| DueDate      | Date    | Milestone due date       |
| Status       | Text    | Milestone status (e.g., Planned, Achieved, Delayed) |

## Relationships

- **Projects** and **Tasks**: One-to-Many.
- **Projects** and **Milestones**: One-to-Many.
- **Employees** and **Tasks**: One-to-Many (via `AssignedToEmployeeID` in Tasks).
- **Tasks** and **Assignments**: One-to-Many (a task can have multiple employees assigned, or an employee can be assigned to multiple tasks).
- **Employees** and **Assignments**: One-to-Many.
- **Tasks** and **Dependencies**: One-to-Many (a task can have multiple dependencies, and be depended upon by multiple tasks).

## Queries

- **Project Progress**: Get all tasks for a specific project and their current status.
- **Employee Workload**: List all tasks assigned to a specific employee and their due dates.
- **Overdue Tasks**: Find all tasks that are past their due date and not yet completed.
- **Project Milestones**: Get all milestones for a project and their status.

## Reports

- **Project Summary Report**: A report showing all projects, their status, and key dates.
- **Task List by Project**: A detailed list of all tasks for each project, including assigned employees and status.
- **Employee Task Report**: A report summarizing tasks assigned to each employee.
- **Gantt Chart Data**: Data that can be used to generate a Gantt chart, showing project timelines and task dependencies.
