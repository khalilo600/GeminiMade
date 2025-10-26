# 12 - Weather Dashboard

**Technologies:** HTML, CSS, JavaScript (API Integration, Local Storage)

This project builds upon the basic weather app by creating a more comprehensive weather dashboard. It will involve fetching current weather and a multi-day forecast, and potentially allowing users to save favorite locations.

## Project Goal:

Develop a dynamic weather dashboard that displays current weather conditions and a multi-day forecast for a user-specified city, with an option to save cities.

## Key Features to Implement:

*   **City Search:** An input field to search for weather by city name.
*   **Current Weather Display:** Show current temperature, weather description, humidity, wind speed, and an appropriate weather icon.
*   **5-Day Forecast:** Display a forecast for the next 5 days, including date, temperature (high/low), and weather icon/description.
*   **API Integration:** Utilize a weather API (e.g., OpenWeatherMap) to fetch both current weather and forecast data.
*   **Save/Load Cities (Optional):** Allow users to save frequently visited cities to `localStorage` and quickly access their weather.
*   **Error Handling:** Provide clear feedback for invalid city names or API errors.
*   **Responsive Design:** Ensure the dashboard layout adapts well to different screen sizes.

## Learning Objectives:

Upon completing this project, you should be able to:

*   Make multiple API calls to retrieve different types of data (current weather, forecast).
*   Process and display more complex JSON data structures.
*   Dynamically generate HTML elements for the forecast cards.
*   Manage application state for current city and saved cities.
*   (Optional) Implement `localStorage` for persistent user preferences.

## Getting Started:

1.  **Get an API Key:** Obtain an API key from a weather service like OpenWeatherMap.
2.  **HTML Structure:** Create sections for city search, current weather display, and the 5-day forecast. Include placeholders for dynamic content.
3.  **CSS Styling:** Design a visually appealing dashboard with clear separation between current weather and forecast. Use Flexbox or Grid for the forecast cards.
4.  **JavaScript Logic:**
    *   Handle user input for city search.
    *   Make API calls for current weather and forecast data.
    *   Parse the responses and update the DOM for both current weather and forecast.
    *   Implement error handling.
    *   (Optional) Implement `localStorage` for saving cities.

## Deliverables:

*   `index.html`
*   `style.css`
*   `script.js`

---

This project is a comprehensive exercise in API integration and dynamic UI updates, building a practical and useful application. Good luck!