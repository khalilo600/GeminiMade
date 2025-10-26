document.addEventListener('DOMContentLoaded', () => {
    const searchInput = document.getElementById('searchInput');
    const searchBtn = document.getElementById('searchBtn');
    const recipeResults = document.getElementById('recipeResults');
    const errorMsg = document.getElementById('errorMsg');

    async function searchRecipes(query) {
        if (!query) {
            errorMsg.textContent = 'Please enter an ingredient or recipe name.';
            recipeResults.innerHTML = '';
            return;
        }

        const url = `https://www.themealdb.com/api/json/v1/1/search.php?s=${query}`;

        try {
            const response = await fetch(url);
            if (!response.ok) {
                throw new Error(`Error: ${response.status} ${response.statusText}`);
            }
            const data = await response.json();
            displayRecipes(data.meals);
            errorMsg.textContent = ''; // Clear any previous error messages
        } catch (error) {
            recipeResults.innerHTML = '';
            errorMsg.textContent = 'Failed to fetch recipes. Please try again later.';
            console.error('Error fetching recipe data:', error);
        }
    }

    function displayRecipes(meals) {
        recipeResults.innerHTML = '';
        if (!meals) {
            errorMsg.textContent = 'No recipes found. Try a different search term.';
            return;
        }

        meals.forEach(meal => {
            const recipeCard = document.createElement('div');
            recipeCard.classList.add('recipe-card');
            recipeCard.innerHTML = `
                <img src="${meal.strMealThumb}" alt="${meal.strMeal}">
                <div class="recipe-card-body">
                    <h3>${meal.strMeal}</h3>
                    <a href="${meal.strSource || meal.strYoutube}" target="_blank">View Recipe</a>
                </div>
            `;
            recipeResults.appendChild(recipeCard);
        });
    }

    searchBtn.addEventListener('click', () => {
        searchRecipes(searchInput.value.trim());
    });

    searchInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            searchRecipes(searchInput.value.trim());
        }
    });
});