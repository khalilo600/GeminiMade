// script.js for 17-Functional-Programming

document.addEventListener('DOMContentLoaded', () => {
    const demonstrateButton = document.getElementById('demonstrateButton');
    const outputDiv = document.getElementById('output');

    if (demonstrateButton && outputDiv) {
        demonstrateButton.addEventListener('click', () => {
            let outputContent = '<h3>Demonstration Output:</h3>';

            // 1. Pure Functions
            outputContent += '<h4>Pure Functions:</h4>';
            // Pure function: always returns same result for same inputs, no side effects
            function addPure(a, b) {
                return a + b;
            }
            outputContent += `<p>Pure function addPure(5, 3): ${addPure(5, 3)}</p>`;

            // Impure function: modifies external state
            let globalCounter = 0;
            function incrementImpure(num) {
                globalCounter += num;
                return globalCounter;
            }
            outputContent += `<p>Impure function incrementImpure(1) (globalCounter before: ${globalCounter}): ${incrementImpure(1)}</p>`;
            outputContent += `<p>globalCounter after: ${globalCounter}</p>`;
            outputContent += `<p>Impure function incrementImpure(2) (globalCounter before: ${globalCounter}): ${incrementImpure(2)}</p>`;
            outputContent += `<p>globalCounter after: ${globalCounter}</p>`;

            // 2. Immutability
            outputContent += '<h4>Immutability:</h4>';
            const originalArray = [1, 2, 3];
            // Creating a new array instead of modifying the original
            const newArray = [...originalArray, 4];
            outputContent += `<p>Original Array: ${originalArray}</p>`;
            outputContent += `<p>New Array (using spread): ${newArray}</p>`;

            const originalObject = { a: 1, b: 2 };
            // Creating a new object instead of modifying the original
            const newObject = { ...originalObject, c: 3 };
            outputContent += `<p>Original Object: ${JSON.stringify(originalObject)}</p>`;
            outputContent += `<p>New Object (using spread): ${JSON.stringify(newObject)}</p>`;

            // 3. Higher-Order Functions (Array Methods)
            outputContent += '<h4>Higher-Order Functions (Array Methods):</h4>';
            const numbers = [1, 2, 3, 4, 5];

            // map
            const doubled = numbers.map(num => num * 2);
            outputContent += `<p>numbers.map(num => num * 2): ${doubled}</p>`;

            // filter
            const evens = numbers.filter(num => num % 2 === 0);
            outputContent += `<p>numbers.filter(num => num % 2 === 0): ${evens}</p>`;

            // reduce
            const sum = numbers.reduce((acc, curr) => acc + curr, 0);
            outputContent += `<p>numbers.reduce((acc, curr) => acc + curr, 0): ${sum}</p>`;

            // 4. Function Composition
            outputContent += '<h4>Function Composition:</h4>';
            const toUpperCase = str => str.toUpperCase();
            const addExclamation = str => str + "!";
            const reverseString = str => str.split('').reverse().join('');

            // Compose functions manually
            const greetAndTransform = str => addExclamation(toUpperCase(reverseString(str)));
            outputContent += `<p>greetAndTransform("hello"): ${greetAndTransform("hello")}</p>`; // OLLEH!

            outputDiv.innerHTML = outputContent;
        });
    }
});