document.addEventListener('DOMContentLoaded', () => {
    const quantityInput = document.getElementById('quantity');
    const addToCartBtn = document.querySelector('.add-to-cart-btn');

    addToCartBtn.addEventListener('click', () => {
        const quantity = quantityInput.value;
        alert(`Added ${quantity} item(s) to cart! (This is a placeholder action)`);
        // In a real application, you would send this to a backend or update a cart state
    });

    console.log("E-commerce Product Page loaded!");
});