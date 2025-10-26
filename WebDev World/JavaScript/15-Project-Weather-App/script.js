// script.js for 15-Project-Weather-App

document.addEventListener('DOMContentLoaded', () => {
    // --- API Configuration (Mocked) ---
    // In a real application, you would get a free API key from a service like OpenWeatherMap.
    // For this project, we will simulate API calls.
    const MOCK_API_KEY = "YOUR_MOCK_API_KEY"; // Placeholder
    const MOCK_BASE_URL = "https://api.openweathermap.org/data/2.5/weather"; // Conceptual URL

    // --- DOM Elements ---
    const cityInput = document.getElementById('city-input');
    const searchBtn = document.getElementById('search-btn');
    const loadingSpinner = document.getElementById('loading-spinner');
    const errorMessage = document.getElementById('error-message');
    const weatherDisplay = document.getElementById('weather-display');
    const cityNameElement = document.getElementById('city-name');
    const temperatureElement = document.getElementById('temperature');
    const descriptionElement = document.getElementById('description');
    const humidityElement = document.getElementById('humidity');
    const windSpeedElement = document.getElementById('wind-speed');

    // --- Helper Functions ---

    /**
     * Toggles the visibility of the loading spinner.
     * @param {boolean} show - True to show, false to hide.
     */
    function toggleLoading(show) {
        if (show) {
            loadingSpinner.classList.remove('hide');
        } else {
            loadingSpinner.classList.add('hide');
        }
    }

    /**
     * Displays an error message to the user.
     * @param {string} message - The error message to display.
     */
    function displayError(message) {
        errorMessage.textContent = message;
        errorMessage.classList.remove('hide');
        weatherDisplay.classList.add('hide');
    }

    /**
     * Clears any displayed error messages.
     */
    function clearError() {
        errorMessage.textContent = '';
        errorMessage.classList.add('hide');
    }

    /**
     * Simulates fetching weather data for a given city.
     * In a real app, this would make an actual API call.
     * @param {string} city - The city name.
     * @returns {Promise<object>} A promise that resolves with mock weather data or rejects with an error.
     */
    async function fetchWeather(city) {
        toggleLoading(true);
        clearError();
        weatherDisplay.classList.add('hide');

        return new Promise((resolve, reject) => {
            setTimeout(() => {
                toggleLoading(false);
                const lowerCaseCity = city.toLowerCase();

                // Mock data for a few cities
                if (lowerCaseCity === "london") {
                    resolve({
                        name: "London",
                        main: { temp: 10, humidity: 80 },
                        weather: [{ description: "cloudy skies" }],
                        wind: { speed: 5.2 }
                    });
                } else if (lowerCaseCity === "new york") {
                    resolve({
                        name: "New York",
                        main: { temp: 18, humidity: 65 },
                        weather: [{ description: "clear sky" }],
                        wind: { speed: 3.5 }
                    });
                } else if (lowerCaseCity === "tokyo") {
                    resolve({
                        name: "Tokyo",
                        main: { temp: 25, humidity: 70 },
                        weather: [{ description: "sunny" }],
                        wind: { speed: 2.1 }
                    });
                } else if (lowerCaseCity === "paris") {
                    resolve({
                        name: "Paris",
                        main: { temp: 14, humidity: 75 },
                        weather: [{ description: "light rain" }],
                        wind: { speed: 6.0 }
                    });
                } else {
                    reject(new Error("City not found or invalid."));
                }
            }, 1500); // Simulate network delay
        });
    }

    /**
     * Displays the weather data on the page.
     * @param {object} data - The weather data object.
     */
    function displayWeather(data) {
        cityNameElement.textContent = data.name;
        temperatureElement.textContent = `Temperature: ${data.main.temp}°C`;
        descriptionElement.textContent = `Description: ${data.weather[0].description}`;
        humidityElement.textContent = `Humidity: ${data.main.humidity}%`;
        windSpeedElement.textContent = `Wind Speed: ${data.wind.speed} m/s`;
        weatherDisplay.classList.remove('hide');
    }

    /**
     * Handles the search button click event.
     */
    async function handleSearch() {
        const city = cityInput.value.trim();
        if (city === "") {
            displayError("Please enter a city name.");
            return;
        }

        try {
            const weatherData = await fetchWeather(city);
            displayWeather(weatherData);
        } catch (error) {
            displayError(error.message);
            console.error("Weather fetch error:", error);
        }
    }

    // --- Event Listeners ---
    searchBtn.addEventListener('click', handleSearch);

    cityInput.addEventListener('keypress', (event) => {
        if (event.key === 'Enter') {
            handleSearch();
        }
    });

    // Initial load (optional, could fetch weather for a default city)
    // handleSearch("London");
});