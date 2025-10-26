// script.js (main module)
import { greet, capitalize } from './utils.js';
import { add, subtract } from './math.js';

const outputDiv = document.getElementById('output');

function logOutput(message) {
    outputDiv.innerHTML += `<p>${message}</p>`;
    console.log(message);
}

logOutput("<h2>Using Utility Module (utils.js)</h2>");
logOutput(greet("Alice"));
logOutput(`Capitalized: ${capitalize("hello world")}`);

logOutput("<h2>Using Math Module (math.js)</h2>");
logOutput(`Addition: 10 + 5 = ${add(10, 5)}`);
logOutput(`Subtraction: 10 - 5 = ${subtract(10, 5)}`);

logOutput("Modules demonstration complete.");