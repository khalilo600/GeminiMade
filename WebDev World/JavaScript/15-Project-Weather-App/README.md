# 15 - Project: Weather App

In this project, you will build a simple weather application that fetches weather data from a public API and displays it to the user. This project will help you practice asynchronous JavaScript (Promises, async/await), working with APIs, and DOM manipulation.

## Project Brief

Create a web-based weather application that:

*   Allows the user to enter a city name.
*   Fetches current weather data for that city from a weather API.
*   Displays key weather information (e.g., temperature, description, humidity, wind speed).
*   Handles potential errors (e.g., city not found, network issues).
*   Has a clean and user-friendly interface.

## Files to Create/Modify

*   `index.html`: The main HTML structure for the weather app.
*   `style.css`: Styles for the app's layout and appearance.
*   `script.js`: JavaScript logic for fetching data, updating the DOM, and handling user input.

## How to Approach This Project

1.  **Get an API Key:** You'll need a free API key from a weather service. OpenWeatherMap is a popular choice. Sign up on their website to get one.
    *   [OpenWeatherMap](https://openweathermap.org/api)

2.  **HTML Structure (`index.html`):**
    *   Create an input field for the city name and a button to trigger the search.
    *   Elements to display the city name, temperature, weather description, humidity, and wind speed.
    *   An area to display error messages.

3.  **Basic Styling (`style.css`):**
    *   Style the input field, button, and weather display area.
    *   Make it visually appealing and responsive.

4.  **JavaScript Logic (`script.js`):**
    *   **API Key and Base URL:** Store your API key and the base URL for the weather API.
    *   **DOM Elements:** Get references to the HTML elements you'll need to interact with.
    *   **`fetchWeather()` function:**
        *   Takes the city name as an argument.
        *   Constructs the API URL.
        *   Uses `fetch()` (or `async/await` with `fetch()`) to make an HTTP request to the weather API.
        *   Parses the JSON response.
        *   Calls a function to display the weather data or an error message.
    *   **`displayWeather()` function:** Takes the weather data object and updates the DOM elements.
    *   **`displayError()` function:** Takes an error message and displays it to the user.
    *   **Event Listener:** Attach an event listener to the search button or the input field (e.g., on `keypress` for Enter key).

## Example API Call (Conceptual):

```javascript
const apiKey = "YOUR_API_KEY";
const baseUrl = "https://api.openweathermap.org/data/2.5/weather";

async function getWeatherData(city) {
  try {
    const response = await fetch(`${baseUrl}?q=${city}&appid=${apiKey}&units=metric`);
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    const data = await response.json();
    return data;
  } catch (error) {
    console.error("Error fetching weather data:", error);
    throw error; // Re-throw to be caught by the caller
  }
}
```

## Further Exploration (Optional):

- Add a loading spinner while fetching data.
- Display weather icons based on the weather condition.
- Implement a feature to get weather by current location (Geolocation API).
- Show a 5-day forecast.
- Allow users to save favorite cities.

---

This project is a great way to practice working with external APIs and handling asynchronous operations, which are common tasks in modern web development. Next, we will explore Object-Oriented Programming in JavaScript.