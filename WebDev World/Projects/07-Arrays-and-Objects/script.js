const outputDiv = document.getElementById('output');

function logOutput(message) {
    outputDiv.innerHTML += `<p>${message}</p>`;
    console.log(message);
}

logOutput("<h2>Arrays</h2>");
// Array creation
let fruits = ["Apple", "Banana", "Cherry"];
logOutput(`Initial Array: ${fruits}`);

// Accessing elements
logOutput(`First fruit: ${fruits[0]}`);
logOutput(`Last fruit: ${fruits[fruits.length - 1]}`);

// Modifying elements
fruits[1] = "Blueberry";
logOutput(`Modified Array: ${fruits}`);

// Adding elements
fruits.push("Date"); // Add to end
fruits.unshift("Apricot"); // Add to beginning
logOutput(`Array after adding: ${fruits}`);

// Removing elements
fruits.pop(); // Remove from end
fruits.shift(); // Remove from beginning
logOutput(`Array after removing: ${fruits}`);

// Iterating arrays
logOutput("Iterating through fruits:");
fruits.forEach(fruit => logOutput(`- ${fruit}`));

logOutput("<h2>Objects</h2>");
// Object creation
let person = {
    firstName: "John",
    lastName: "Doe",
    age: 30,
    isStudent: false,
    hobbies: ["reading", "hiking"]
};
logOutput(`Initial Object: ${JSON.stringify(person)}`);

// Accessing properties
logOutput(`Person's first name: ${person.firstName}`);
logOutput(`Person's age: ${person['age']}`);

// Modifying properties
person.age = 31;
logOutput(`Modified age: ${person.age}`);

// Adding properties
person.email = "john.doe@example.com";
logOutput(`Object after adding email: ${JSON.stringify(person)}`);

// Deleting properties
delete person.isStudent;
logOutput(`Object after deleting isStudent: ${JSON.stringify(person)}`);

// Iterating objects
logOutput("Iterating through person properties:");
for (let key in person) {
    logOutput(`- ${key}: ${person[key]}`);
}

logOutput("Arrays and Objects demonstration complete.");