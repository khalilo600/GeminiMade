const outputDiv = document.getElementById('output');

function logOutput(message) {
    outputDiv.innerHTML += `<p>${message}</p>`;
    console.log(message);
}

logOutput("<h2>Function Declaration</h2>");
// Function Declaration
function greet(name) {
    return `Hello, ${name}!`;
}
logOutput(greet("Alice"));

logOutput("<h2>Function Expression</h2>");
// Function Expression
const add = function(a, b) {
    return a + b;
};
logOutput(`5 + 3 = ${add(5, 3)}`);

logOutput("<h2>Arrow Function</h2>");
// Arrow Function
const multiply = (a, b) => a * b;
logOutput(`4 * 6 = ${multiply(4, 6)}`);

logOutput("<h2>Function with Default Parameters</h2>");
function sayHello(name = "Guest") {
    return `Hello, ${name}!`;
}
logOutput(sayHello());
logOutput(sayHello("Bob"));

logOutput("<h2>Immediately Invoked Function Expression (IIFE)</h2>");
(function() {
    let message = "This runs immediately!";
    logOutput(message);
})();

logOutput("Functions demonstration complete.");