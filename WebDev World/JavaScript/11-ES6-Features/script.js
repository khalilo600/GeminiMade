// script.js for 11-ES6-Features

document.addEventListener('DOMContentLoaded', () => {
    const demonstrateButton = document.getElementById('demonstrateButton');
    const outputDiv = document.getElementById('output');

    if (demonstrateButton && outputDiv) {
        demonstrateButton.addEventListener('click', () => {
            let outputContent = '<h3>Demonstration Output:</h3>';

            // 1. Template Literals
            outputContent += '<h4>Template Literals:</h4>';
            const name = "Charlie";
            const age = 28;
            const greeting = `Hello, my name is ${name} and I am ${age} years old.`;
            outputContent += `<p>Greeting: ${greeting}</p>`;
            const multiLine = `This is a
multi-line string
using template literals.`;
            outputContent += `<p>Multi-line string:<pre>${multiLine}</pre></p>`;

            // 2. Destructuring Assignment
            outputContent += '<h4>Destructuring Assignment:</h4>';
            // Array destructuring
            const colors = ["red", "green", "blue"];
            const [firstColor, secondColor, thirdColor] = colors;
            outputContent += `<p>Array Destructuring: First: ${firstColor}, Second: ${secondColor}, Third: ${thirdColor}</p>`;

            // Object destructuring
            const person = { firstName: "John", lastName: "Doe", job: "Engineer" };
            const { firstName, job } = person;
            outputContent += `<p>Object Destructuring: Name: ${firstName}, Job: ${job}</p>`;

            // 3. Spread and Rest Operators
            outputContent += '<h4>Spread and Rest Operators:</h4>';
            // Spread operator (arrays)
            const arr1 = [1, 2, 3];
            const arr2 = [...arr1, 4, 5];
            outputContent += `<p>Spread Array: ${arr2}</p>`;

            // Spread operator (objects)
            const obj1 = { a: 1, b: 2 };
            const obj2 = { ...obj1, c: 3, a: 10 }; // 'a' will be overwritten
            outputContent += `<p>Spread Object: ${JSON.stringify(obj2)}</p>`;

            // Rest parameter
            function sumAll(...numbers) {
                return numbers.reduce((acc, curr) => acc + curr, 0);
            }
            outputContent += `<p>Rest Parameter sumAll(1, 2, 3, 4, 5): ${sumAll(1, 2, 3, 4, 5)}</p>`;

            // 4. Classes
            outputContent += '<h4>Classes:</h4>';
            class Animal {
                constructor(species) {
                    this.species = species;
                }
                makeSound() {
                    return `The ${this.species} makes a sound.`;
                }
            }

            class Dog extends Animal {
                constructor(name) {
                    super("dog");
                    this.name = name;
                }
                bark() {
                    return `${this.name} says Woof!`;
                }
            }

            const myDog = new Dog("Buddy");
            outputContent += `<p>Class Example: ${myDog.makeSound()} and ${myDog.bark()}</p>`;

            // 5. Default Parameters
            outputContent += '<h4>Default Parameters:</h4>';
            function greetUser(user = "Guest") {
                return `Hello, ${user}!`;
            }
            outputContent += `<p>greetUser(): ${greetUser()}</p>`;
            outputContent += `<p>greetUser("Sarah"): ${greetUser("Sarah")}</p>`;

            outputDiv.innerHTML = outputContent;
        });
    }
});