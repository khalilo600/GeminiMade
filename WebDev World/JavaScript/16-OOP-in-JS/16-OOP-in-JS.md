# 16 - OOP in JavaScript

Object-Oriented Programming (OOP) is a programming paradigm based on the concept of "objects", which can contain data (attributes or properties) and code (methods). JavaScript, while primarily a prototype-based language, provides syntax (ES6 classes) that makes it easier to implement OOP principles like encapsulation, inheritance, and polymorphism.

## Key OOP Concepts:

1.  **Encapsulation:** Bundling data (properties) and methods that operate on the data within a single unit (object). It also involves restricting direct access to some of an object's components, which is often achieved through conventions or closures in JavaScript.

2.  **Inheritance:** A mechanism where a new class (subclass/child class) derives properties and methods from an existing class (superclass/parent class). This promotes code reuse.

3.  **Polymorphism:** The ability of an object to take on many forms. In OOP, it often refers to the ability of different classes to be treated as instances of a common superclass, and for methods to behave differently based on the object's type.

4.  **Abstraction:** Hiding the complex implementation details and showing only the necessary features of an object. In JavaScript, this is often achieved through interfaces (conceptual, not explicit) or by exposing only public methods.

## Classes (ES6+):

ES6 `class` syntax provides a cleaner and more familiar way to create objects and handle inheritance, though under the hood, JavaScript still uses prototypes.

### Defining a Class:

```javascript
class Animal {
  constructor(name, species) {
    this.name = name;
    this.species = species;
  }

  makeSound() {
    console.log("Generic animal sound");
  }

  // Getter
  get info() {
    return `${this.name} is a ${this.species}.`;
  }

  // Setter
  set newName(name) {
    this.name = name;
  }

  // Static method (belongs to the class itself, not instances)
  static identify() {
    console.log("This is an Animal class.");
  }
}

const dog = new Animal("Buddy", "Dog");
console.log(dog.info); // Output: Buddy is a Dog.
dog.makeSound(); // Output: Generic animal sound
Animal.identify(); // Output: This is an Animal class.
```

### Inheritance with `extends` and `super`:

Use the `extends` keyword to create a subclass, and `super()` in the constructor to call the parent class's constructor.

```javascript
class Dog extends Animal {
  constructor(name, breed) {
    super(name, "Dog"); // Call parent constructor with fixed species
    this.breed = breed;
  }

  makeSound() {
    console.log("Woof! Woof!"); // Polymorphism: overrides parent method
  }

  fetch() {
    console.log(`${this.name} is fetching the ball.`);
  }
}

const myDog = new Dog("Max", "Golden Retriever");
console.log(myDog.info); // Output: Max is a Dog.
myDog.makeSound(); // Output: Woof! Woof!
myDog.fetch();

const cat = new Animal("Whiskers", "Cat");
cat.makeSound(); // Output: Generic animal sound
```

## Prototypes (Under the Hood):

Before ES6 classes, OOP in JavaScript was primarily achieved through prototypes. Every JavaScript object has a prototype, which is also an object. All objects inherit properties and methods from their prototype.

```javascript
function Person(name) {
  this.name = name;
}

Person.prototype.greet = function() {
  return `Hello, my name is ${this.name}.`;
};

const p1 = new Person("Eve");
console.log(p1.greet());
```

## What you will learn:

- The fundamental principles of Object-Oriented Programming (Encapsulation, Inheritance, Polymorphism, Abstraction).
- How to define classes in JavaScript using ES6 `class` syntax.
- Implementing inheritance with `extends` and `super`.
- Understanding getters, setters, and static methods in classes.
- A brief overview of JavaScript's prototype-based inheritance model.

## Further Reading:

- [MDN Web Docs: Classes](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes)
- [MDN Web Docs: Inheritance and the prototype chain](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Inheritance_and_the_prototype_chain)
- [W3Schools: JavaScript Classes](https://www.w3schools.com/js/js_classes.asp)