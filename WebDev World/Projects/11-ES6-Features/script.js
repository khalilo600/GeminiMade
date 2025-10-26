const outputDiv = document.getElementById('output');

function logOutput(message) {
    outputDiv.innerHTML += `<p>${message}</p>`;
    console.log(message);
}

logOutput("<h2>1. `let` and `const`</h2>");
let name = "Alice";
const PI = 3.14159;
logOutput(`Name: ${name}, PI: ${PI}`);

// PI = 3.14; // This would cause an error

logOutput("<h2>2. Arrow Functions</h2>");
const add = (a, b) => a + b;
logOutput(`Arrow function add(5, 3): ${add(5, 3)}`);

const greet = name => `Hello, ${name}!`;
logOutput(`Arrow function greet("Bob"): ${greet("Bob")}`);

logOutput("<h2>3. Template Literals</h2>");
const product = "Laptop";
const price = 1200;
logOutput(`The ${product} costs $${price}.`);

logOutput("<h2>4. Destructuring Assignment</h2>");
// Array Destructuring
const colors = ["red", "green", "blue"];
const [firstColor, secondColor] = colors;
logOutput(`First color: ${firstColor}, Second color: ${secondColor}`);

// Object Destructuring
const user = { id: 1, username: "jsuser", email: "js@example.com" };
const { username, email } = user;
logOutput(`Username: ${username}, Email: ${email}`);

logOutput("<h2>5. Spread and Rest Operators</h2>");
// Spread Operator (arrays)
const arr1 = [1, 2];
const arr2 = [3, 4];
const combinedArr = [...arr1, ...arr2];
logOutput(`Combined Array: ${combinedArr}`);

// Spread Operator (objects)
const obj1 = { a: 1, b: 2 };
const obj2 = { c: 3, d: 4 };
const combinedObj = { ...obj1, ...obj2 };
logOutput(`Combined Object: ${JSON.stringify(combinedObj)}`);

// Rest Operator (in functions)
function sum(...numbers) {
    return numbers.reduce((acc, curr) => acc + curr, 0);
}
logOutput(`Sum of (1, 2, 3, 4): ${sum(1, 2, 3, 4)}`);

logOutput("<h2>6. Classes</h2>");
class Person {
    constructor(name, age) {
        this.name = name;
        this.age = age;
    }

    greet() {
        return `Hi, my name is ${this.name} and I am ${this.age} years old.`;
    }
}

const person1 = new Person("Charlie", 28);
logOutput(person1.greet());

class Student extends Person {
    constructor(name, age, studentId) {
        super(name, age);
        this.studentId = studentId;
    }

    study() {
        return `${this.name} (ID: ${this.studentId}) is studying.`;
    }
}

const student1 = new Student("Diana", 20, "S12345");
logOutput(student1.greet());
logOutput(student1.study());

logOutput("ES6 Features demonstration complete.");