// script.js for 05-Functions

document.addEventListener('DOMContentLoaded', () => {
    const demonstrateButton = document.getElementById('demonstrateButton');
    const outputDiv = document.getElementById('output');

    if (demonstrateButton && outputDiv) {
        demonstrateButton.addEventListener('click', () => {
            let outputContent = '<h3>Demonstration Output:</h3>';

            // 1. Function Declaration
            function greet(name) {
                return `Hello, ${name}!`;
            }
            outputContent += `<p>Function Declaration (greet("Alice")): ${greet("Alice")}</p>`;

            // 2. Function Expression
            const sayHello = function(name) {
                return `Greetings, ${name}!`;
            };
            outputContent += `<p>Function Expression (sayHello("Bob")): ${sayHello("Bob")}</p>`;

            // 3. Arrow Function
            const add = (a, b) => a + b;
            outputContent += `<p>Arrow Function (add(5, 7)): ${add(5, 7)}</p>`;

            const subtract = (a, b) => {
                // Multi-line arrow function
                return a - b;
            };
            outputContent += `<p>Multi-line Arrow Function (subtract(10, 3)): ${subtract(10, 3)}</p>`;

            // Function with no return (implicitly returns undefined)
            function doNothing() {
                let message = "I do nothing";
            }
            outputContent += `<p>Function with no explicit return (doNothing()): ${doNothing()}</p>`;

            // Scope example (localVar is not accessible here)
            function showScope() {
                let localVar = "I am local to showScope";
                outputContent += `<p>Inside showScope: ${localVar}</p>`;
            }
            showScope();
            // Trying to access localVar here would cause an error.

            // 4. Callback Function Example
            outputContent += '<h4>Callback Function:</h4>';
            function processUserInput(callback) {
                const name = "User"; // Simulate user input
                callback(name);
            }

            function displayGreeting(userName) {
                outputContent += `<p>Callback executed. Greeting for: ${userName}</p>`;
            }

            processUserInput(displayGreeting);

            outputDiv.innerHTML = outputContent;
        });
    }
});