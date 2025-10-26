# 11-Movie-Database-Browser

## Description

A web application that allows users to search for movies and view basic information about them (title, year, type, poster). It fetches data from the OMDB API.

## Features

*   Search for movies by title.
*   Displays movie posters, titles, years, and types.
*   Handles cases where no movies are found or API errors occur.

## How to Run

1.  **Obtain an API Key:**
    *   Go to [OMDB API](http://www.omdbapi.com/apikey.aspx).
    *   Sign up for a free API key.

2.  **Update `script.js`:**
    *   Open `script.js` in the project directory (`/home/nk/Documents/gemini_Oct/WebDev World/Projects/11-Movie-Database-Browser/script.js`).
    *   Replace `'YOUR_OMDB_API_KEY'` with the API key you obtained from OMDB.

    ```javascript
    const apiKey = 'YOUR_OMDB_API_KEY'; // <--- Replace this line
    ```

3.  **Open in Browser:**
    *   Navigate to the project directory:
        `cd /home/nk/Documents/gemini_Oct/WebDev World/Projects/11-Movie-Database-Browser`
    *   Open `index.html` in your web browser.

## Technologies Used

*   HTML5
*   CSS3
*   JavaScript
*   OMDB API