# 06-Music-Player

## Description

A simple web-based music player built with HTML, CSS, and JavaScript. It allows users to play, pause, skip tracks, and see the progress of the current song.

## Features

*   Play/Pause functionality.
*   Previous/Next track controls.
*   Displays song title, artist, and album art.
*   Progress bar to show current playback position and allow seeking.
*   Automatic playback of the next song when the current one ends.

## How to Run

1.  **Add Music Files:**
    *   Create a folder named `music` inside the project directory (`/home/nk/Documents/gemini_Oct/WebDev World/Projects/06-Music-Player/`).
    *   Place your `.mp3` music files inside this `music` folder.
    *   **Important:** Update the `songs` array in `script.js` with the correct paths and details for your music files. For example:
        ```javascript
        const songs = [
            {
                title: 'Your Song Title',
                artist: 'Your Artist Name',
                src: './music/your-song-file.mp3',
                cover: 'https://via.placeholder.com/150/FF5733/FFFFFF?text=Album+Art' // Or path to your album art
            },
            // Add more songs here
        ];
        ```

2.  **Open in Browser:**
    *   Navigate to the project directory:
        `cd /home/nk/Documents/gemini_Oct/WebDev World/Projects/06-Music-Player`
    *   Open `index.html` in your web browser.

## Technologies Used

*   HTML5
*   CSS3
*   JavaScript
*   Font Awesome (for icons)