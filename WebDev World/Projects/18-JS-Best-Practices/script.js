// Use strict mode to catch common coding mistakes and "unsafe" actions.
'use strict';

const outputDiv = document.getElementById('output');

function logOutput(message) {
    outputDiv.innerHTML += `<p>${message}</p>`;
    console.log(message);
}

logOutput("<h2>1. Use `const` and `let` instead of `var`</h2>");
// `const` for variables that won't be reassigned.
const APP_NAME = "BestPracticesApp";
// `let` for variables that might be reassigned.
let counter = 0;
counter++;
logOutput(`App Name: ${APP_NAME}, Counter: ${counter}`);

logOutput("<h2>2. Avoid Global Variables</h2>");
// Encapsulate variables within functions or modules.
(function() {
    let privateMessage = "This is a private message.";
    logOutput(`Inside IIFE: ${privateMessage}`);
})();
// console.log(privateMessage); // This would cause an error

logOutput("<h2>3. Use Descriptive Variable and Function Names</h2>");
const getUserData = (userId) => {
    // ... fetch user data
    return { id: userId, name: "Jane Doe" };
};
const activeUserId = 123;
const userData = getUserData(activeUserId);
logOutput(`User Data for ID ${activeUserId}: ${JSON.stringify(userData)}`);

logOutput("<h2>4. Write Pure Functions (where possible)</h2>");
// Pure function: no side effects, always returns same output for same input.
const calculateTax = (price, taxRate) => price * taxRate;
logOutput(`Tax for $100 at 5%: $${calculateTax(100, 0.05)}`);

logOutput("<h2>5. Comment Your Code (Wisely)</h2>");
// Explain *why* code does something, not just *what* it does.
/*
 * This function processes user input.
 * It sanitizes the input to prevent XSS attacks
 * and then stores it in the database.
 */
function processUserInput(input) {
    // ... implementation
    return `Processed: ${input}`;
}
logOutput(processUserInput("Hello <script>alert('xss')</script>"));

logOutput("<h2>6. Modularize Your Code</h2>");
// Break down code into smaller, reusable modules (as shown in Project 13).
logOutput("See Project 13 for an example of modularization.");

logOutput("<h2>7. Handle Errors Gracefully</h2>");
// Use try...catch for predictable error handling (as shown in Project 12).
logOutput("See Project 12 for an example of error handling.");

logOutput("JavaScript Best Practices demonstration complete.");