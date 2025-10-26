// script.js for 07-Arrays-and-Objects

document.addEventListener('DOMContentLoaded', () => {
    const demonstrateButton = document.getElementById('demonstrateButton');
    const outputDiv = document.getElementById('output');

    if (demonstrateButton && outputDiv) {
        demonstrateButton.addEventListener('click', () => {
            let outputContent = '<h3>Demonstration Output:</h3>';

            // --- Arrays ---
            outputContent += '<h4>Arrays:</h4>';

            // Creating Arrays
            const fruits = ["Apple", "Banana", "Cherry"];
            outputContent += `<p>Initial fruits array: ${fruits}</p>`;

            // Accessing Array Elements
            outputContent += `<p>First fruit (fruits[0]): ${fruits[0]}</p>`;
            outputContent += `<p>Second fruit (fruits[1]): ${fruits[1]}</p>`;

            // Modifying Arrays
            fruits[1] = "Orange";
            outputContent += `<p>fruits[1] = "Orange"; -> fruits: ${fruits}</p>`;

            fruits.push("Grape");
            outputContent += `<p>fruits.push("Grape"); -> fruits: ${fruits}</p>`;

            fruits.pop();
            outputContent += `<p>fruits.pop(); -> fruits: ${fruits}</p>`;

            fruits.unshift("Mango");
            outputContent += `<p>fruits.unshift("Mango"); -> fruits: ${fruits}</p>`;

            fruits.shift();
            outputContent += `<p>fruits.shift(); -> fruits: ${fruits}</p>`;

            const numbers = [1, 2, 3, 4, 5];
            const slicedNumbers = numbers.slice(1, 4); // [2, 3, 4]
            outputContent += `<p>Original numbers for slice: ${numbers}</p>`;
            outputContent += `<p>numbers.slice(1, 4): ${slicedNumbers}</p>`;

            const splicedNumbers = [10, 20, 30, 40, 50];
            splicedNumbers.splice(2, 1, 35, 38); // At index 2, remove 1 element, add 35, 38
            outputContent += `<p>Original numbers for splice: [10, 20, 30, 40, 50]</p>`;
            outputContent += `<p>splicedNumbers.splice(2, 1, 35, 38): ${splicedNumbers}</p>`; // [10, 20, 35, 38, 40, 50]

            // --- Objects ---
            outputContent += '<h4>Objects:</h4>';

            // Creating Object
            const person = {
                firstName: "John",
                lastName: "Doe",
                age: 30,
                isStudent: false,
                hobbies: ["reading", "hiking"],
                address: {
                    street: "123 Main St",
                    city: "Anytown"
                },
                greet: function() {
                    return `Hello, my name is ${this.firstName}`;
                }
            };
            outputContent += `<p>Initial person object: ${JSON.stringify(person, null, 2)}</p>`;

            // Accessing Object Properties
            outputContent += `<p>person.firstName: ${person.firstName}</p>`;
            outputContent += `<p>person["lastName"]: ${person["lastName"]}</p>`;
            let propName = "age";
            outputContent += `<p>person[propName] (where propName is "age"): ${person[propName]}</p>`;
            outputContent += `<p>person.address.city: ${person.address.city}</p>`;
            outputContent += `<p>person.greet(): ${person.greet()}</p>`;

            // Modifying Objects
            person.age = 31;
            outputContent += `<p>person.age = 31; -> person.age: ${person.age}</p>`;

            person.job = "Developer";
            outputContent += `<p>person.job = "Developer"; -> person.job: ${person.job}</p>`;

            delete person.isStudent;
            outputContent += `<p>delete person.isStudent; -> person.isStudent: ${person.isStudent} (undefined)</p>`;

            // Object Methods
            outputContent += `<p>Object.keys(person): ${Object.keys(person)}</p>`;
            outputContent += `<p>Object.values(person): ${Object.values(person)}</p>`;
            outputContent += `<p>Object.entries(person): ${JSON.stringify(Object.entries(person))}</p>`;

            outputDiv.innerHTML = outputContent;
        });
    }
});