
# Movie & TV Show Library Database Schema

This document outlines the schema for a Movie & TV Show Library database. This database is designed to catalog movies, TV shows, actors, directors, genres, and track user ratings and watchlists.

## Tables

The database consists of the following tables:

- **Genres**: Categorizes movies and TV shows.
- **Actors**: Stores information about actors.
- **Directors**: Stores information about directors/creators.
- **Movies**: Stores movie details.
- **TVShows**: Stores TV show details.
- **Episodes**: Stores episode details for TV shows.
- **MovieActors**: Links movies to actors.
- **TVShowActors**: Links TV shows to actors.
- **MovieGenres**: Links movies to genres.
- **TVShowGenres**: Links TV shows to genres.
- **Users**: Stores user profiles for the library.
- **Ratings**: Stores user ratings for movies and TV shows.
- **Watchlist**: Allows users to track movies and TV shows they want to watch.

### Genres

| Field     | Type    | Description              |
|-----------|---------|--------------------------|
| GenreID   | Integer | Primary Key              |
| GenreName | Text    | Name of the genre        |

### Actors

| Field       | Type    | Description              |
|-------------|---------|--------------------------|
| ActorID     | Integer | Primary Key              |
| FirstName   | Text    | Actor's first name       |
| LastName    | Text    | Actor's last name        |
| DateOfBirth | Date    | Actor's date of birth    |

### Directors

| Field       | Type    | Description              |
|-------------|---------|--------------------------|
| DirectorID  | Integer | Primary Key              |
| FirstName   | Text    | Director's first name    |
| LastName    | Text    | Director's last name     |
| DateOfBirth | Date    | Director's date of birth |

### Movies

| Field           | Type     | Description              |
|-----------------|----------|--------------------------|
| MovieID         | Integer  | Primary Key              |
| Title           | Text     | Movie title              |
| ReleaseYear     | Integer  | Year of release          |
| DurationMinutes | Integer  | Duration in minutes      |
| Synopsis        | Text     | Movie synopsis           |
| DirectorID      | Integer  | Foreign Key to `Directors`|

### TVShows

| Field             | Type     | Description              |
|-------------------|----------|--------------------------|
| TVShowID          | Integer  | Primary Key              |
| Title             | Text     | TV Show title            |
| StartYear         | Integer  | Year show started        |
| EndYear           | Integer  | Year show ended (if applicable) |
| Synopsis          | Text     | TV Show synopsis         |
| CreatorDirectorID | Integer  | Foreign Key to `Directors` (for creator/main director) |

### Episodes

| Field        | Type     | Description              |
|--------------|----------|--------------------------|
| EpisodeID    | Integer  | Primary Key              |
| TVShowID     | Integer  | Foreign Key to `TVShows` |
| SeasonNumber | Integer  | Season number            |
| EpisodeNumber| Integer  | Episode number within the season |
| Title        | Text     | Episode title            |
| AirDate      | Date     | Air date of the episode  |

### MovieActors

| Field        | Type    | Description              |
|--------------|---------|--------------------------|
| MovieActorID | Integer | Primary Key              |
| MovieID      | Integer | Foreign Key to `Movies`  |
| ActorID      | Integer | Foreign Key to `Actors`  |

### TVShowActors

| Field        | Type    | Description              |
|--------------|---------|--------------------------|
| TVShowActorID| Integer | Primary Key              |
| TVShowID     | Integer | Foreign Key to `TVShows` |
| ActorID      | Integer | Foreign Key to `Actors`  |

### MovieGenres

| Field        | Type    | Description              |
|--------------|---------|--------------------------|
| MovieGenreID | Integer | Primary Key              |
| MovieID      | Integer | Foreign Key to `Movies`  |
| GenreID      | Integer | Foreign Key to `Genres`  |

### TVShowGenres

| Field        | Type    | Description              |
|--------------|---------|--------------------------|
| TVShowGenreID| Integer | Primary Key              |
| TVShowID     | Integer | Foreign Key to `TVShows` |
| GenreID      | Integer | Foreign Key to `Genres`  |

### Users

| Field     | Type     | Description              |
|-----------|----------|--------------------------|
| UserID    | Integer  | Primary Key              |
| Username  | Text     | Unique username          |
| Email     | Text     | User's email address     |
| CreatedAt | DateTime | Date user was created    |

### Ratings

| Field      | Type     | Description              |
|------------|----------|--------------------------|
| RatingID   | Integer  | Primary Key              |
| UserID     | Integer  | Foreign Key to `Users`   |
| MovieID    | Integer  | Foreign Key to `Movies` (Optional) |
| TVShowID   | Integer  | Foreign Key to `TVShows` (Optional) |
| Rating     | Integer  | Rating (1-5 stars)       |
| RatingDate | Date     | Date of the rating       |

### Watchlist

| Field       | Type     | Description              |
|-------------|----------|--------------------------|
| WatchlistID | Integer  | Primary Key              |
| UserID      | Integer  | Foreign Key to `Users`   |
| MovieID     | Integer  | Foreign Key to `Movies` (Optional) |
| TVShowID    | Integer  | Foreign Key to `TVShows` (Optional) |
| AddedDate   | Date     | Date item was added to watchlist |

## Relationships

- **Directors** and **Movies**: One-to-Many.
- **Directors** and **TVShows**: One-to-Many.
- **TVShows** and **Episodes**: One-to-Many.
- **Movies** and **MovieActors**: One-to-Many.
- **Actors** and **MovieActors**: One-to-Many.
- **TVShows** and **TVShowActors**: One-to-Many.
- **Actors** and **TVShowActors**: One-to-Many.
- **Movies** and **MovieGenres**: One-to-Many.
- **Genres** and **MovieGenres**: One-to-Many.
- **TVShows** and **TVShowGenres**: One-to-Many.
- **Genres** and **TVShowGenres**: One-to-Many.
- **Users** and **Ratings**: One-to-Many.
- **Movies** and **Ratings**: One-to-Many.
- **TVShows** and **Ratings**: One-to-Many.
- **Users** and **Watchlist**: One-to-Many.
- **Movies** and **Watchlist**: One-to-Many.
- **TVShows** and **Watchlist**: One-to-Many.

## Queries

- **Movies by Genre**: List all movies belonging to a specific genre.
- **TV Shows by Actor**: Find all TV shows an actor has appeared in.
- **User's Rated Content**: Get all movies/TV shows a specific user has rated.
- **Average Rating for a Movie/TV Show**: Calculate the average rating for a given title.
- **Content on Watchlist**: List all movies/TV shows on a user's watchlist.

## Reports

- **Movie Catalog**: A report listing all movies with their directors, genres, and average ratings.
- **TV Show Guide**: A report detailing TV shows, their seasons, and episodes.
- **Actor Filmography**: A report showing all movies and TV shows an actor has participated in.
- **User's Viewing History**: A report summarizing a user's ratings and watchlist items.
