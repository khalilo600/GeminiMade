const outputDiv = document.getElementById('output');

function logOutput(message) {
    outputDiv.innerHTML += `<p>${message}</p>`;
    console.log(message);
}

logOutput("<h2>1. Class Definition and Object Instantiation</h2>");

class Animal {
    constructor(name, species) {
        this.name = name;
        this.species = species;
    }

    makeSound() {
        return `${this.name} makes a sound.`;
    }

    getInfo() {
        return `${this.name} is a ${this.species}.`;
    }
}

const dog = new Animal("Buddy", "Dog");
const cat = new Animal("Whiskers", "Cat");

logOutput(dog.getInfo());
logOutput(dog.makeSound());
logOutput(cat.getInfo());
logOutput(cat.makeSound());

logOutput("<h2>2. Inheritance (extends keyword)</h2>");

class Dog extends Animal {
    constructor(name, breed) {
        super(name, "Dog"); // Call the parent constructor
        this.breed = breed;
    }

    makeSound() {
        return `${this.name} barks!`; // Override parent method
    }

    fetchBall() {
        return `${this.name} fetches the ball.`;
    }
}

const goldenRetriever = new Dog("Max", "Golden Retriever");
logOutput(goldenRetriever.getInfo());
logOutput(goldenRetriever.makeSound());
logOutput(goldenRetriever.fetchBall());

logOutput("<h2>3. Encapsulation (using # private fields - modern JS)</h2>
<small>Note: Private fields are a newer feature and might not be supported in all environments.</small>");

class BankAccount {
    #balance; // Private field

    constructor(initialBalance) {
        this.#balance = initialBalance;
    }

    deposit(amount) {
        if (amount > 0) {
            this.#balance += amount;
            return `Deposited ${amount}. New balance: ${this.#balance}`;
        }
        return "Deposit amount must be positive.";
    }

    withdraw(amount) {
        if (amount > 0 && amount <= this.#balance) {
            this.#balance -= amount;
            return `Withdrew ${amount}. New balance: ${this.#balance}`;
        }
        return "Invalid withdrawal amount or insufficient funds.";
    }

    getBalance() {
        return `Current balance: ${this.#balance}`;
    }
}

const myAccount = new BankAccount(500);
logOutput(myAccount.getBalance());
logOutput(myAccount.deposit(200));
logOutput(myAccount.withdraw(100));
logOutput(myAccount.withdraw(700)); // Insufficient funds
// logOutput(myAccount.#balance); // This would be a syntax error (private access)

logOutput("OOP in JavaScript demonstration complete.");