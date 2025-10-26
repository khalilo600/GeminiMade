document.addEventListener('DOMContentLoaded', () => {
    const root = document.documentElement;
    const baseColorInput = document.getElementById('baseColor');
    const spacingInput = document.getElementById('spacing');
    const spacingValueSpan = document.getElementById('spacingValue');

    // Function to update CSS variables
    function updateCssVariables() {
        root.style.setProperty('--primary-color', baseColorInput.value);
        root.style.setProperty('--spacing', `${spacingInput.value}px`);
        spacingValueSpan.textContent = `${spacingInput.value}px`;
    }

    // Event listeners for input changes
    baseColorInput.addEventListener('input', updateCssVariables);
    spacingInput.addEventListener('input', updateCssVariables);

    // Initial update
    updateCssVariables();

    console.log("CSS Variables script loaded.");
});