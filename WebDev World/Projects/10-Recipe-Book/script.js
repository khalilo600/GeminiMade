document.addEventListener('DOMContentLoaded', () => {
    const recipeSearchInput = document.getElementById('recipeSearchInput');
    const addRecipeBtn = document.getElementById('addRecipeBtn');
    const recipeList = document.getElementById('recipeList');
    const recipeModal = document.getElementById('recipeModal');
    const closeButton = document.querySelector('.close-button');
    const modalRecipeTitle = document.getElementById('modalRecipeTitle');
    const modalRecipeIngredients = document.getElementById('modalRecipeIngredients');
    const modalRecipeInstructions = document.getElementById('modalRecipeInstructions');
    const saveRecipeModalBtn = document.getElementById('saveRecipeModalBtn');

    let recipes = JSON.parse(localStorage.getItem('recipes')) || [];
    let editingIndex = -1; // -1 means no recipe is being edited

    function saveRecipes() {
        localStorage.setItem('recipes', JSON.stringify(recipes));
    }

    function renderRecipes(filter = '') {
        recipeList.innerHTML = '';
        const filteredRecipes = recipes.filter(recipe =>
            recipe.title.toLowerCase().includes(filter.toLowerCase())
        );

        if (filteredRecipes.length === 0 && filter !== '') {
            recipeList.innerHTML = '<p style="text-align: center;">No recipes found matching your search.</p>';
            return;
        } else if (filteredRecipes.length === 0 && filter === '') {
            recipeList.innerHTML = '<p style="text-align: center;">No recipes added yet. Click "Add New Recipe" to start!</p>';
            return;
        }


        filteredRecipes.forEach((recipe, index) => {
            const recipeCard = document.createElement('div');
            recipeCard.classList.add('recipe-card');
            recipeCard.innerHTML = "`
                <div class="recipe-card-body">
                    <h3>${recipe.title}</h3>
                    <h4>Ingredients:</h4>
                    <p>${recipe.ingredients.split('\n').map(ing => `<li>${ing}</li>`).join('')}</p>
                    <h4>Instructions:</h4>
                    <p>${recipe.instructions.split('\n').map(inst => `<li>${inst}</li>`).join('')}</p>
                    <div class="actions">
                        <button class="edit-btn" data-index="${index}">Edit</button>
                        <button class="delete-btn" data-index="${index}">Delete</button>
                    </div>
                </div>
            `";
            recipeList.appendChild(recipeCard);
        });
    }

    addRecipeBtn.addEventListener('click', () => {
        editingIndex = -1;
        modalRecipeTitle.value = '';
        modalRecipeIngredients.value = '';
        modalRecipeInstructions.value = '';
        recipeModal.style.display = 'block';
    });

    closeButton.addEventListener('click', () => {
        recipeModal.style.display = 'none';
    });

    window.addEventListener('click', (e) => {
        if (e.target === recipeModal) {
            recipeModal.style.display = 'none';
        }
    });

    saveRecipeModalBtn.addEventListener('click', () => {
        const title = modalRecipeTitle.value.trim();
        const ingredients = modalRecipeIngredients.value.trim();
        const instructions = modalRecipeInstructions.value.trim();

        if (title && ingredients && instructions) {
            const newRecipe = { title, ingredients, instructions };
            if (editingIndex === -1) {
                recipes.push(newRecipe);
            } else {
                recipes[editingIndex] = newRecipe;
            }
            saveRecipes();
            renderRecipes();
            recipeModal.style.display = 'none';
        } else {
            alert('Please fill in all fields.');
        }
    });

    recipeList.addEventListener('click', (e) => {
        if (e.target.classList.contains('edit-btn')) {
            editingIndex = parseInt(e.target.dataset.index);
            const recipeToEdit = recipes[editingIndex];
            modalRecipeTitle.value = recipeToEdit.title;
            modalRecipeIngredients.value = recipeToEdit.ingredients;
            modalRecipeInstructions.value = recipeToEdit.instructions;
            recipeModal.style.display = 'block';
        } else if (e.target.classList.contains('delete-btn')) {
            const indexToDelete = parseInt(e.target.dataset.index);
            if (confirm('Are you sure you want to delete this recipe?')) {
                recipes.splice(indexToDelete, 1);
                saveRecipes();
                renderRecipes();
            }
        }
    });

    recipeSearchInput.addEventListener('keyup', () => {
        renderRecipes(recipeSearchInput.value.trim());
    });

    renderRecipes();
});