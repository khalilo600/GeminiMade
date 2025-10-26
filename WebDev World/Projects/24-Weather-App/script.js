document.addEventListener('DOMContentLoaded', () => {
    const cityInput = document.getElementById('cityInput');
    const searchBtn = document.getElementById('searchBtn');
    const cityName = document.getElementById('cityName');
    const temperature = document.getElementById('temperature');
    const description = document.getElementById('description');
    const humidity = document.getElementById('humidity');
    const windSpeed = document.getElementById('windSpeed');
    const errorMsg = document.getElementById('errorMsg');

    // Replace with your OpenWeatherMap API key
    const apiKey = 'YOUR_OPENWEATHERMAP_API_KEY'; 

    async function fetchWeather(city) {
        if (!city) {
            errorMsg.textContent = 'Please enter a city name.';
            return;
        }

        const url = `https://api.openweathermap.org/data/2.5/weather?q=${city}&appid=${apiKey}&units=metric`;

        try {
            const response = await fetch(url);
            if (!response.ok) {
                if (response.status === 404) {
                    throw new Error('City not found.');
                } else {
                    throw new Error(`Error: ${response.status} ${response.statusText}`);
                }
            }
            const data = await response.json();
            displayWeather(data);
            errorMsg.textContent = ''; // Clear any previous error messages
        } catch (error) {
            clearWeatherInfo();
            errorMsg.textContent = error.message;
            console.error('Error fetching weather data:', error);
        }
    }

    function displayWeather(data) {
        cityName.textContent = data.name;
        temperature.textContent = `Temperature: ${data.main.temp}°C`;
        description.textContent = `Description: ${data.weather[0].description}`;
        humidity.textContent = `Humidity: ${data.main.humidity}%`;
        windSpeed.textContent = `Wind Speed: ${data.wind.speed} m/s`;
    }

    function clearWeatherInfo() {
        cityName.textContent = '';
        temperature.textContent = '';
        description.textContent = '';
        humidity.textContent = '';
        windSpeed.textContent = '';
    }

    searchBtn.addEventListener('click', () => {
        fetchWeather(cityInput.value.trim());
    });

    cityInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            fetchWeather(cityInput.value.trim());
        }
    });
});