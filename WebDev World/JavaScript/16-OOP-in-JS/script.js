// script.js for 16-OOP-in-JS

document.addEventListener('DOMContentLoaded', () => {
    const demonstrateButton = document.getElementById('demonstrateButton');
    const outputDiv = document.getElementById('output');

    if (demonstrateButton && outputDiv) {
        demonstrateButton.addEventListener('click', () => {
            let outputContent = '<h3>Demonstration Output:</h3>';

            // --- ES6 Classes ---
            outputContent += '<h4>ES6 Classes:</h4>';

            class Animal {
                constructor(name, species) {
                    this.name = name;
                    this.species = species;
                }

                makeSound() {
                    return `The ${this.species} named ${this.name} makes a generic animal sound.`;
                }

                get info() {
                    return `${this.name} is a ${this.species}.`;
                }

                set newName(name) {
                    this.name = name;
                }

                static identify() {
                    return "This is an Animal class.";
                }
            }

            const genericAnimal = new Animal("Leo", "Lion");
            outputContent += `<p>Animal Info: ${genericAnimal.info}</p>`;
            outputContent += `<p>Animal Sound: ${genericAnimal.makeSound()}</p>`;
            genericAnimal.newName = "Simba";
            outputContent += `<p>Animal new name: ${genericAnimal.info}</p>`;
            outputContent += `<p>Static Method: ${Animal.identify()}</p>`;

            class Dog extends Animal {
                constructor(name, breed) {
                    super(name, "Dog"); // Call parent constructor with fixed species
                    this.breed = breed;
                }

                makeSound() {
                    return `${this.name} says Woof! Woof!`; // Polymorphism: overrides parent method
                }

                fetch() {
                    return `${this.name} (${this.breed}) is fetching the ball.`;
                }
            }

            const myDog = new Dog("Max", "Golden Retriever");
            outputContent += `<p>Dog Info: ${myDog.info}</p>`;
            outputContent += `<p>Dog Sound: ${myDog.makeSound()}</p>`;
            outputContent += `<p>Dog Action: ${myDog.fetch()}</p>`;

            const anotherAnimal = new Animal("Whiskers", "Cat");
            outputContent += `<p>Another Animal Sound: ${anotherAnimal.makeSound()}</p>`;

            // --- Prototypes (Under the Hood) ---
            outputContent += '<h4>Prototypes:</h4>';

            function Person(name) {
                this.name = name;
            }

            Person.prototype.greet = function() {
                return `Hello, my name is ${this.name}. (from prototype)`;
            };

            const p1 = new Person("Eve");
            outputContent += `<p>Person (prototype) greet: ${p1.greet()}</p>`;

            outputDiv.innerHTML = outputContent;
        });
    }
});