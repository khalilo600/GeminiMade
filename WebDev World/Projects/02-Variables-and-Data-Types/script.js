const outputDiv = document.getElementById('output');

// String
let greeting = "Hello, JavaScript!";
outputDiv.innerHTML += `<p>String: ${greeting} (Type: ${typeof greeting})</p>`;

// Number
let age = 30;
outputDiv.innerHTML += `<p>Number: ${age} (Type: ${typeof age})</p>`;

// Boolean
let isStudent = true;
outputDiv.innerHTML += `<p>Boolean: ${isStudent} (Type: ${typeof isStudent})</p>`;

// Array
let colors = ["red", "green", "blue"];
outputDiv.innerHTML += `<p>Array: ${colors} (Type: ${typeof colors})</p>`;

// Object
let person = { name: "Alice", age: 25 };
outputDiv.innerHTML += `<p>Object: ${JSON.stringify(person)} (Type: ${typeof person})</p>`;

// Null
let car = null;
outputDiv.innerHTML += `<p>Null: ${car} (Type: ${typeof car})</p>`;

// Undefined
let city;
outputDiv.innerHTML += `<p>Undefined: ${city} (Type: ${typeof city})</p>`;

console.log("Demonstrating variables and data types:");
console.log("Greeting:", greeting, typeof greeting);
console.log("Age:", age, typeof age);
console.log("Is Student:", isStudent, typeof isStudent);
console.log("Colors:", colors, typeof colors);
console.log("Person:", person, typeof person);
console.log("Car:", car, typeof car);
console.log("City:", city, typeof city);
