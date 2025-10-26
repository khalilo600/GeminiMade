const outputDiv = document.getElementById('output');

function logOutput(message) {
    outputDiv.innerHTML += `<p>${message}</p>`;
    console.log(message);
}

// Global Scope
let globalVar = "I am a global variable.";
logOutput(`Global Scope: ${globalVar}`);

function functionScopeExample() {
    // Function Scope
    let functionVar = "I am a function-scoped variable.";
    logOutput(`Function Scope: ${functionVar}`);
    logOutput(`Accessing globalVar from function: ${globalVar}`);
}
functionScopeExample();
// logOutput(functionVar); // This would cause an error: functionVar is not defined

logOutput("<h2>Block Scope (let and const)</h2>");
if (true) {
    let blockVar = "I am a block-scoped variable.";
    const blockConst = "I am a block-scoped constant.";
    var oldVar = "I am an old var-scoped variable."; // var is not block-scoped
    logOutput(`Block Scope (inside if): ${blockVar}, ${blockConst}`);
}
// logOutput(blockVar); // Error: blockVar is not defined
// logOutput(blockConst); // Error: blockConst is not defined
logOutput(`Accessing oldVar outside block: ${oldVar}`); // oldVar is accessible due to var's function scope

logOutput("<h2>Closures</h2>");
function outerFunction(outerVariable) {
    return function innerFunction(innerVariable) {
        logOutput(`Outer Variable: ${outerVariable}`);
        logOutput(`Inner Variable: ${innerVariable}`);
        logOutput(`Sum: ${outerVariable + innerVariable}`);
    };
}

const newFunction = outerFunction(10);
newFunction(5);

const anotherFunction = outerFunction(20);
anotherFunction(7);

logOutput("Scope and Closures demonstration complete.");