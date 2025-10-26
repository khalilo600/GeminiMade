const cityInput = document.getElementById('city-input');
const getWeatherBtn = document.getElementById('get-weather-btn');
const weatherDisplay = document.getElementById('weather-display');
const cityName = document.getElementById('city-name');
const temperature = document.getElementById('temperature');
const description = document.getElementById('description');
const humidity = document.getElementById('humidity');
const windSpeed = document.getElementById('wind-speed');
const errorMessage = document.getElementById('error-message');

const API_KEY = 'YOUR_API_KEY'; // Replace with your OpenWeatherMap API key
const BASE_URL = 'https://api.openweathermap.org/data/2.5/weather';

getWeatherBtn.addEventListener('click', fetchWeather);

async function fetchWeather() {
    const city = cityInput.value.trim();
    if (!city) {
        displayError("Please enter a city name.");
        return;
    }

    hideElements();
    errorMessage.classList.add('hide');

    try {
        const response = await fetch(`${BASE_URL}?q=${city}&appid=${API_KEY}&units=metric`);
        if (!response.ok) {
            if (response.status === 404) {
                throw new Error("City not found.");
            } else {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
        }
        const data = await response.json();
        displayWeather(data);
    } catch (error) {
        displayError(error.message);
        console.error("Error fetching weather:", error);
    }
}

function displayWeather(data) {
    cityName.textContent = data.name;
    temperature.textContent = `${Math.round(data.main.temp)}°C`;
    description.textContent = data.weather[0].description;
    humidity.textContent = `Humidity: ${data.main.humidity}%`;
    windSpeed.textContent = `Wind Speed: ${data.wind.speed} m/s`;
    weatherDisplay.classList.remove('hide');
}

function displayError(message) {
    errorMessage.textContent = `Error: ${message}`;
    errorMessage.classList.remove('hide');
}

function hideElements() {
    weatherDisplay.classList.add('hide');
    errorMessage.classList.add('hide');
}

// Initial state
hideElements();