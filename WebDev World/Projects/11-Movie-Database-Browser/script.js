document.addEventListener('DOMContentLoaded', () => {
    const movieSearchInput = document.getElementById('movieSearchInput');
    const searchMovieBtn = document.getElementById('searchMovieBtn');
    const movieResults = document.getElementById('movieResults');
    const errorMsg = document.getElementById('errorMsg');

    // Replace with your OMDB API key
    const apiKey = 'YOUR_OMDB_API_KEY'; 

    async function searchMovies(query) {
        if (!query) {
            errorMsg.textContent = 'Please enter a movie title.';
            movieResults.innerHTML = '';
            return;
        }

        const url = `https://www.omdbapi.com/?s=${query}&apikey=${apiKey}`;

        try {
            const response = await fetch(url);
            if (!response.ok) {
                throw new Error(`Error: ${response.status} ${response.statusText}`);
            }
            const data = await response.json();
            if (data.Response === 'True') {
                displayMovies(data.Search);
                errorMsg.textContent = '';
            } else {
                movieResults.innerHTML = '';
                errorMsg.textContent = data.Error;
            }
        } catch (error) {
            movieResults.innerHTML = '';
            errorMsg.textContent = 'Failed to fetch movie data. Please try again later.';
            console.error('Error fetching movie data:', error);
        }
    }

    function displayMovies(movies) {
        movieResults.innerHTML = '';
        movies.forEach(movie => {
            const movieCard = document.createElement('div');
            movieCard.classList.add('movie-card');
            movieCard.innerHTML = `
                <img src="${movie.Poster !== 'N/A' ? movie.Poster : 'https://via.placeholder.com/300x450?text=No+Image'}" alt="${movie.Title}">
                <div class="movie-card-body">
                    <h3>${movie.Title}</h3>
                    <p>Year: ${movie.Year}</p>
                    <p>Type: ${movie.Type}</p>
                </div>
            `;
            movieResults.appendChild(movieCard);
        });
    }

    searchMovieBtn.addEventListener('click', () => {
        searchMovies(movieSearchInput.value.trim());
    });

    movieSearchInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            searchMovies(movieSearchInput.value.trim());
        }
    });
});