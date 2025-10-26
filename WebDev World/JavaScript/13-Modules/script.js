import { add, subtract, multiply } from './math.js';
import myCapitalizeFunction from './utils.js';
import * as MathFunctions from './math.js';

document.addEventListener('DOMContentLoaded', () => {
    const demonstrateButton = document.getElementById('demonstrateButton');
    const outputDiv = document.getElementById('output');

    if (demonstrateButton && outputDiv) {
        demonstrateButton.addEventListener('click', () => {
            let outputContent = '<h3>Demonstration Output:</h3>';

            outputContent += '<h4>Named Imports from math.js:</h4>';
            outputContent += `<p>add(10, 5): ${add(10, 5)}</p>`;
            outputContent += `<p>subtract(10, 5): ${subtract(10, 5)}</p>`;
            outputContent += `<p>multiply(4, 2): ${multiply(4, 2)}</p>`;

            outputContent += '<h4>Default Import from utils.js:</h4>';
            outputContent += `<p>myCapitalizeFunction("hello"): ${myCapitalizeFunction("hello")}</p>`;

            outputContent += '<h4>Import all as object from math.js:</h4>';
            outputContent += `<p>MathFunctions.add(2, 3): ${MathFunctions.add(2, 3)}</p>`;

            outputDiv.innerHTML = outputContent;
        });
    }
});