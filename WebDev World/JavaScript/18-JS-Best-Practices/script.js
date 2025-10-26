// script.js for 18-JS-Best-Practices

document.addEventListener('DOMContentLoaded', () => {
    const generalPracticesBtn = document.getElementById('generalPracticesBtn');
    const generalOutput = document.getElementById('generalOutput');
    const debounceInput = document.getElementById('debounceInput');
    const debounceOutput = document.getElementById('debounceOutput');
    const errorHandlingBtn = document.getElementById('errorHandlingBtn');
    const errorOutput = document.getElementById('errorOutput');

    // --- General Coding Practices ---
    if (generalPracticesBtn) {
        generalPracticesBtn.addEventListener('click', () => {
            let outputContent = '<h4>General Practices Demo:</h4>';

            // Use const and let
            const PI = 3.14159;
            let counter = 0;
            counter++;
            // PI = 3.14; // Would cause error
            outputContent += `<p>const PI: ${PI}, let counter: ${counter}</p>`;

            // Strict Equality
            outputContent += `<p>5 == '5': ${5 == '5'} (Avoid)</p>`;
            outputContent += `<p>5 === '5': ${5 === '5'} (Use this!)</p>`;

            generalOutput.innerHTML = outputContent;
        });
    }

    // --- Performance: Debouncing ---
    // Simple debounce function
    const debounce = (func, delay) => {
        let timeoutId;
        return function(...args) {
            clearTimeout(timeoutId);
            timeoutId = setTimeout(() => {
                func.apply(this, args);
            }, delay);
        };
    };

    const handleDebouncedInput = (event) => {
        debounceOutput.textContent = `Debounced input: ${event.target.value} (processed)`;
        console.log(`Debounced input: ${event.target.value}`);
    };

    if (debounceInput) {
        debounceInput.addEventListener('input', debounce(handleDebouncedInput, 500));
        debounceOutput.textContent = 'Start typing to see debounced output...';
    }

    // --- Error Handling ---
    if (errorHandlingBtn) {
        errorHandlingBtn.addEventListener('click', () => {
            errorOutput.innerHTML = '<h4>Error Handling Demo:</h4>';
            try {
                // Simulate an error
                const data = JSON.parse('{invalid json}');
                errorOutput.innerHTML += `<p>Parsed data: ${data}</p>`;
            } catch (error) {
                errorOutput.innerHTML += `<p style="color: red;">Caught an error: ${error.message}</p>`;
                console.error("Error caught:", error);
            } finally {
                errorOutput.innerHTML += `<p>Error handling attempt finished.</p>`;
            }

            // Another example: trying to access property of undefined
            try {
                let obj = undefined;
                // This will throw a TypeError
                console.log(obj.property);
            } catch (error) {
                errorOutput.innerHTML += `<p style="color: red;">Caught another error: ${error.name}: ${error.message}</p>`;
                console.error("Error caught:", error);
            }
        });
    }
});