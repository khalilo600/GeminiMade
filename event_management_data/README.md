
# Event Management System Database Schema

This document outlines the schema for an Event Management System database. This database is designed to plan events, manage attendees, venues, speakers, and sessions.

## Tables

The database consists of the following tables:

- **Events**: Stores core event information.
- **Venues**: Stores information about event locations.
- **Attendees**: Stores information about event attendees.
- **Registrations**: Links attendees to events.
- **Speakers**: Stores information about event speakers.
- **Sessions**: Stores information about individual sessions within an event.

### Events

| Field       | Type     | Description              |
|-------------|----------|--------------------------|
| EventID     | Integer  | Primary Key              |
| EventName   | Text     | Name of the event        |
| Description | Text     | Event description        |
| StartDate   | Date     | Event start date         |
| EndDate     | Date     | Event end date           |
| VenueID     | Integer  | Foreign Key to `Venues`  |
| Status      | Text     | Event status (e.g., Planned, Active, Completed) |

### Venues

| Field        | Type    | Description              |
|--------------|---------|--------------------------|
| VenueID      | Integer | Primary Key              |
| VenueName    | Text    | Name of the venue        |
| Address      | Text    | Venue's address          |
| Capacity     | Integer | Seating capacity of the venue |

### Attendees

| Field       | Type    | Description              |
|-------------|---------|--------------------------|
| AttendeeID  | Integer | Primary Key              |
| FirstName   | Text    | Attendee's first name    |
| LastName    | Text    | Attendee's last name     |
| Email       | Text    | Attendee's email address |
| Company     | Text    | Attendee's company (optional) |

### Registrations

| Field          | Type    | Description              |
|----------------|---------|--------------------------|
| RegistrationID | Integer | Primary Key              |
| EventID        | Integer | Foreign Key to `Events`  |
| AttendeeID     | Integer | Foreign Key to `Attendees`|
| RegistrationDate| Date    | Date of registration     |

### Speakers

| Field       | Type    | Description              |
|-------------|---------|--------------------------|
| SpeakerID   | Integer | Primary Key              |
| FirstName   | Text    | Speaker's first name     |
| LastName    | Text    | Speaker's last name      |
| Email       | Text    | Speaker's email address  |
| Bio         | Text    | Speaker's biography      |
| Company     | Text    | Speaker's company        |

### Sessions

| Field       | Type     | Description              |
|-------------|----------|--------------------------|
| SessionID   | Integer  | Primary Key              |
| EventID     | Integer  | Foreign Key to `Events`  |
| SpeakerID   | Integer  | Foreign Key to `Speakers`|
| SessionName | Text     | Name of the session      |
| Description | Text     | Session description      |
| StartTime   | DateTime | Start time of the session|
| EndTime     | DateTime | End time of the session  |

## Relationships

- **Events** and **Registrations**: One-to-Many.
- **Attendees** and **Registrations**: One-to-Many.
- **Events** and **Sessions**: One-to-Many.
- **Speakers** and **Sessions**: One-to-Many.
- **Venues** and **Events**: One-to-Many.

## Queries

- **Event Attendees**: Get a list of all attendees for a specific event.
- **Speaker Schedule**: Find all sessions a specific speaker is presenting.
- **Events at a Venue**: List all events scheduled at a particular venue.
- **Registered Attendees for a Session**: (Requires a linking table between Attendees and Sessions, or can be derived from Registrations and Sessions).

## Reports

- **Event Roster**: A report listing all registered attendees for an event, including their contact information.
- **Speaker Lineup**: A report detailing all speakers and their respective sessions for an event.
- **Venue Utilization Report**: A report showing events scheduled at each venue and their capacities.
- **Event Summary Report**: A report summarizing key details for each event, including dates, venue, and number of registrations.
