# 11 - ES6 Features

ECMAScript 2015, also known as ES6 or ES2015, was a significant update to JavaScript that introduced many new features and syntax improvements. These features have become standard in modern JavaScript development, making the language more powerful, readable, and easier to work with.

## Key ES6 Features:

1.  **`let` and `const`:**
    - Block-scoped variable declarations, replacing `var` for better control over variable scope. (Covered in Variables and Data Types module).

2.  **Arrow Functions (`=>`):**
    - A more concise syntax for writing function expressions, especially useful for short, anonymous functions. They also handle the `this` keyword differently (lexical `this`). (Covered in Functions module).

3.  **Template Literals (Template Strings):**
    - Allow for easier string interpolation and multi-line strings using backticks `` ` ``.

    ```javascript
    const name = "Alice";
    const age = 30;
    const greeting = `Hello, my name is ${name} and I am ${age} years old.`;
    console.log(greeting);

    const multiLine = `This is a
multi-line string.`;
    console.log(multiLine);
    ```

4.  **Destructuring Assignment:**
    - Allows you to unpack values from arrays or properties from objects into distinct variables.

    ```javascript
    // Array destructuring
    const colors = ["red", "green", "blue"];
    const [firstColor, secondColor] = colors;
    console.log(firstColor); // "red"

    // Object destructuring
    const person = { firstName: "John", lastName: "Doe" };
    const { firstName, lastName } = person;
    console.log(firstName); // "John"
    ```

5.  **Spread and Rest Operators (`...`):**
    - **Spread operator:** Expands an iterable (like an array) into individual elements.

    ```javascript
    const arr1 = [1, 2, 3];
    const arr2 = [...arr1, 4, 5]; // [1, 2, 3, 4, 5]
    const obj1 = { a: 1, b: 2 };
    const obj2 = { ...obj1, c: 3 }; // { a: 1, b: 2, c: 3 }
    ```

    - **Rest parameter:** Collects an indefinite number of arguments into an array.

    ```javascript
    function sum(...numbers) {
      return numbers.reduce((acc, curr) => acc + curr, 0);
    }
    console.log(sum(1, 2, 3, 4)); // 10
    ```

6.  **Classes:**
    - Syntactic sugar over JavaScript's prototype-based inheritance, providing a cleaner way to create objects and handle inheritance.

    ```javascript
    class Person {
      constructor(name, age) {
        this.name = name;
        this.age = age;
      }

      greet() {
        return `Hello, my name is ${this.name}.`;
      }
    }

    const p1 = new Person("Charlie", 25);
    console.log(p1.greet());
    ```

7.  **Modules (`import` and `export`):**
    - Native support for modularizing JavaScript code, allowing you to organize code into separate files and import/export functionality.

    ```javascript
    // math.js
    export const add = (a, b) => a + b;
    export const subtract = (a, b) => a - b;

    // main.js
    import { add, subtract } from './math.js';
    console.log(add(10, 5));
    ```

8.  **Default Parameters:**
    - Allows function parameters to be initialized with default values if no value or `undefined` is passed.

    ```javascript
    function sayHello(name = "Guest") {
      console.log(`Hello, ${name}!`);
    }
    sayHello();        // Hello, Guest!
    sayHello("David"); // Hello, David!
    ```

## What you will learn:

- Understanding the significant enhancements introduced in ES6.
- Utilizing template literals for easier string manipulation.
- Applying destructuring assignment for cleaner variable extraction.
- Working with the spread and rest operators for array and object operations.
- Using ES6 Classes for object-oriented programming.
- Implementing native JavaScript modules with `import` and `export`.
- Setting default parameters for functions.

## Further Reading:

- [MDN Web Docs: ECMAScript 2015 (ES6) and beyond](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array)
- [W3Schools: ES6 Tutorial](https://www.w3schools.com/js/js_es6.asp)