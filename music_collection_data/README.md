
# Music Collection Database Schema

This document outlines the schema for a Music Collection database. This database is designed to organize music by artist, album, genre, and allow users to create playlists and rate tracks/albums.

## Tables

The database consists of the following tables:

- **Genres**: Categorizes music tracks and albums.
- **Artists**: Stores information about music artists.
- **Albums**: Stores album details.
- **Tracks**: Stores individual track details.
- **Users**: Stores user profiles for the music collection.
- **Playlists**: Stores user-created playlists.
- **PlaylistTracks**: Links playlists to tracks.
- **Ratings**: Stores user ratings for tracks and albums.

### Genres

| Field     | Type    | Description              |
|-----------|---------|--------------------------|
| GenreID   | Integer | Primary Key              |
| GenreName | Text    | Name of the genre        |

### Artists

| Field      | Type    | Description              |
|------------|---------|--------------------------|
| ArtistID   | Integer | Primary Key              |
| ArtistName | Text    | Name of the artist       |
| Bio        | Text    | Artist biography         |

### Albums

| Field       | Type    | Description              |
|-------------|---------|--------------------------|
| AlbumID     | Integer | Primary Key              |
| Title       | Text    | Album title              |
| ArtistID    | Integer | Foreign Key to `Artists` |
| ReleaseYear | Integer | Year of album release    |
| GenreID     | Integer | Foreign Key to `Genres`  |

### Tracks

| Field           | Type    | Description              |
|-----------------|---------|--------------------------|
| TrackID         | Integer | Primary Key              |
| Title           | Text    | Track title              |
| AlbumID         | Integer | Foreign Key to `Albums`  |
| ArtistID        | Integer | Foreign Key to `Artists` |
| DurationSeconds | Integer | Duration of the track in seconds |
| TrackNumber     | Integer | Track number on the album |

### Users

| Field     | Type     | Description              |
|-----------|----------|--------------------------|
| UserID    | Integer  | Primary Key              |
| Username  | Text     | Unique username          |
| Email     | Text     | User's email address     |
| CreatedAt | DateTime | Date user was created    |

### Playlists

| Field        | Type     | Description              |
|--------------|----------|--------------------------|
| PlaylistID   | Integer  | Primary Key              |
| UserID       | Integer  | Foreign Key to `Users`   |
| PlaylistName | Text     | Name of the playlist     |
| CreatedAt    | DateTime | Date playlist was created|

### PlaylistTracks

| Field          | Type    | Description              |
|----------------|---------|--------------------------|
| PlaylistTrackID| Integer | Primary Key              |
| PlaylistID     | Integer | Foreign Key to `Playlists`|
| TrackID        | Integer | Foreign Key to `Tracks`  |

### Ratings

| Field      | Type     | Description              |
|------------|----------|--------------------------|
| RatingID   | Integer  | Primary Key              |
| UserID     | Integer  | Foreign Key to `Users`   |
| TrackID    | Integer  | Foreign Key to `Tracks` (Optional) |
| AlbumID    | Integer  | Foreign Key to `Albums` (Optional) |
| Rating     | Integer  | Rating (1-5 stars)       |
| RatingDate | Date     | Date of the rating       |

## Relationships

- **Genres** and **Albums**: One-to-Many.
- **Artists** and **Albums**: One-to-Many.
- **Albums** and **Tracks**: One-to-Many.
- **Artists** and **Tracks**: One-to-Many.
- **Users** and **Playlists**: One-to-Many.
- **Playlists** and **PlaylistTracks**: One-to-Many.
- **Tracks** and **PlaylistTracks**: One-to-Many.
- **Users** and **Ratings**: One-to-Many.
- **Tracks** and **Ratings**: One-to-Many.
- **Albums** and **Ratings**: One-to-Many.

## Queries

- **Tracks by Artist**: List all tracks by a specific artist.
- **Albums by Genre**: Find all albums belonging to a specific genre.
- **Playlist Contents**: Get all tracks within a specific playlist.
- **User's Rated Music**: Get all tracks/albums a specific user has rated.
- **Top Rated Albums**: List albums with the highest average ratings.

## Reports

- **Artist Discography**: A report detailing all albums and tracks by a specific artist.
- **Playlist Details**: A report showing the tracks in a playlist, including artist and album information.
- **Genre Breakdown**: A report summarizing the number of albums/tracks per genre.
- **User's Music Activity**: A report summarizing a user's playlists and ratings.
