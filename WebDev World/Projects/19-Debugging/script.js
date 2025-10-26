const outputDiv = document.getElementById('output');
const calculateBtn = document.getElementById('calculateBtn');

function logOutput(message) {
    outputDiv.innerHTML += `<p>${message}</p>`;
    console.log(message);
}

let globalValue = 10;

function addNumbers(num1, num2) {
    console.log("Inside addNumbers function.");
    console.log("num1:", num1);
    console.log("num2:", num2);

    let sum = num1 + num2 + globalValue;

    // Intentional error: trying to access a non-existent property
    // let brokenValue = someUndefinedVariable.property;

    return sum;
}

function multiplyNumbers(a, b) {
    console.log("Inside multiplyNumbers function.");
    return a * b;
}

calculateBtn.addEventListener('click', () => {
    logOutput("Button clicked. Starting calculation...");

    let x = 5;
    let y = 7;

    // Set a breakpoint here in your browser's developer tools
    // to inspect x, y, and globalValue before addNumbers is called.
    const resultAdd = addNumbers(x, y);
    logOutput(`Sum result: ${resultAdd}`);

    // Another breakpoint or debugger statement
    debugger; // This will pause execution if dev tools are open

    let p = 3;
    let q = 4;
    const resultMultiply = multiplyNumbers(p, q);
    logOutput(`Multiply result: ${resultMultiply}`);

    // Example of a potential logical error or unexpected behavior
    if (resultAdd > 20) {
        logOutput("Sum is greater than 20.");
    } else {
        logOutput("Sum is 20 or less.");
    }

    logOutput("Calculation complete.");
});

logOutput("Debugging script loaded. Open your browser's developer tools (F12) to start debugging.");