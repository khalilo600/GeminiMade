const outputDiv = document.getElementById('output');

function logOutput(message) {
    outputDiv.innerHTML += `<p>${message}</p>`;
    console.log(message);
}

logOutput("<h2>1. Pure Functions</h2>");
// Pure function: Given the same input, always returns the same output, and has no side effects.
function addPure(a, b) {
    return a + b;
}
logOutput(`Pure function addPure(5, 3): ${addPure(5, 3)}`);

let total = 0;
// Impure function: Modifies external state (side effect)
function addImpure(a, b) {
    total = a + b; // Side effect
    return total;
}
addImpure(5, 3);
logOutput(`Impure function addImpure(5, 3) modifies external 'total': ${total}`);

logOutput("<h2>2. Immutability</h2>");
// Immutability: Data should not be changed after creation.
const originalArray = [1, 2, 3];
logOutput(`Original Array: ${originalArray}`);

// Instead of modifying, create a new array
const newArray = [...originalArray, 4]; // Using spread operator
logOutput(`New Array (original unchanged): ${newArray}`);
logOutput(`Original Array (still unchanged): ${originalArray}`);

const originalObject = { name: "Alice", age: 30 };
logOutput(`Original Object: ${JSON.stringify(originalObject)}`);

const newObject = { ...originalObject, age: 31 }; // Create new object with updated age
logOutput(`New Object (original unchanged): ${JSON.stringify(newObject)}`);
logOutput(`Original Object (still unchanged): ${JSON.stringify(originalObject)}`);

logOutput("<h2>3. Higher-Order Functions (map, filter, reduce)</h2>");
const numbers = [1, 2, 3, 4, 5];
logOutput(`Numbers: ${numbers}`);

// Map: Transforms each element in an array and returns a new array.
const doubledNumbers = numbers.map(num => num * 2);
logOutput(`Doubled Numbers (map): ${doubledNumbers}`);

// Filter: Creates a new array with all elements that pass the test implemented by the provided function.
const evenNumbers = numbers.filter(num => num % 2 === 0);
logOutput(`Even Numbers (filter): ${evenNumbers}`);

// Reduce: Executes a reducer function on each element of the array, resulting in a single output value.
const sumOfNumbers = numbers.reduce((accumulator, currentValue) => accumulator + currentValue, 0);
logOutput(`Sum of Numbers (reduce): ${sumOfNumbers}`);

logOutput("Functional Programming demonstration complete.");