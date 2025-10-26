const outputDiv = document.getElementById('output');
const triggerErrorBtn = document.getElementById('triggerErrorBtn');

function logOutput(message, type = 'info') {
    outputDiv.innerHTML += `<p class="${type}-message">${message}</p>`;
    console.log(message);
}

logOutput("<h2>1. `try...catch` block</h2>");

try {
    // Intentional error: calling a non-existent function
    nonExistentFunction();
    logOutput("This line will not be executed.", "success");
} catch (error) {
    logOutput(`Caught an error: ${error.message}`, "error");
}

logOutput("<h2>2. `try...catch...finally`</h2>");

function divide(a, b) {
    try {
        if (b === 0) {
            throw new Error("Cannot divide by zero!");
        }
        logOutput(`Result of ${a} / ${b}: ${a / b}`, "success");
    } catch (error) {
        logOutput(`Division error: ${error.message}`, "error");
    } finally {
        logOutput("Division attempt finished.");
    }
}

divide(10, 2);
divide(10, 0);

logOutput("<h2>3. Custom Error</h2>");

class CustomValidationError extends Error {
    constructor(message) {
        super(message);
        this.name = "CustomValidationError";
    }
}

function validateInput(input) {
    if (input.length < 5) {
        throw new CustomValidationError("Input must be at least 5 characters long.");
    }
    return "Input is valid.";
}

try {
    logOutput(validateInput("abc"), "success"); // This will throw
} catch (error) {
    if (error instanceof CustomValidationError) {
        logOutput(`Custom Validation Error: ${error.message}`, "error");
    } else {
        logOutput(`Unhandled Error: ${error.message}`, "error");
    }
}

try {
    logOutput(validateInput("abcdef"), "success");
} catch (error) {
    logOutput(`Caught an error: ${error.message}`, "error");
}

triggerErrorBtn.addEventListener('click', () => {
    logOutput("Button clicked, triggering a runtime error...");
    // This will cause a global uncaught error if not wrapped in try-catch
    // The browser's console will show it even if not caught here specifically.
    const obj = {};
    obj.method(); // TypeError: obj.method is not a function
});

logOutput("Error handling demonstration complete.");