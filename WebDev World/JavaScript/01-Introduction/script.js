// script.js for 01-Introduction to JavaScript

document.addEventListener('DOMContentLoaded', () => {
    // Example for external JavaScript interaction
    const externalJsButton = document.getElementById('externalJsButton');
    const outputDiv = document.getElementById('output');

    if (externalJsButton && outputDiv) {
        externalJsButton.addEventListener('click', () => {
            outputDiv.textContent = 'Hello from external JavaScript! The button was clicked.';
            outputDiv.style.color = 'green';
        });
    }

    // You can add more JavaScript examples here as you learn new concepts.
    // For instance, a simple console log to show the script is running.
    console.log('External script loaded successfully!');
});

// This function is called by the inline JavaScript example in index.html
function showInlineAlert() {
    alert('This alert is triggered by inline JavaScript!');
}