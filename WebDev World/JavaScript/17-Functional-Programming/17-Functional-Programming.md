# 17 - Functional Programming

Functional Programming (FP) is a programming paradigm where programs are constructed by applying and composing functions. It is a declarative programming paradigm, meaning that programming is done with expressions or declarations instead of statements. In JavaScript, FP concepts are widely used, especially with array methods like `map`, `filter`, and `reduce`.

## Core Concepts of Functional Programming:

1.  **Pure Functions:**
    - A function is pure if:
        - It always returns the same result given the same arguments (deterministic).
        - It produces no side effects (e.g., doesn't modify global variables, doesn't perform I/O operations).
    - Pure functions are easier to test, debug, and reason about.

    ```javascript
    // Pure function
    function add(a, b) {
      return a + b;
    }

    // Impure function (modifies external state)
    let total = 0;
    function addToTotal(num) {
      total += num;
      return total;
    }
    ```

2.  **Immutability:**
    - Data should not be changed after it's created. Instead of modifying existing data, create new data with the desired changes.
    - This prevents unexpected side effects and makes state management simpler.

    ```javascript
    const originalArray = [1, 2, 3];
    // Impure: Modifies originalArray
    // originalArray.push(4);

    // Pure: Creates a new array
    const newArray = [...originalArray, 4];
    console.log(originalArray); // [1, 2, 3]
    console.log(newArray);     // [1, 2, 3, 4]
    ```

3.  **First-Class Functions:**
    - Functions are treated like any other variable. They can be:
        - Assigned to variables.
        - Passed as arguments to other functions (higher-order functions).
        - Returned as values from other functions.

4.  **Higher-Order Functions:**
    - Functions that take one or more functions as arguments, or return a function as their result.
    - Examples: `map`, `filter`, `reduce`, `forEach`, `setTimeout`.

    ```javascript
    const numbers = [1, 2, 3, 4, 5];

    // map: transforms each element into a new array
    const doubled = numbers.map(num => num * 2); // [2, 4, 6, 8, 10]

    // filter: creates a new array with elements that pass a test
    const evens = numbers.filter(num => num % 2 === 0); // [2, 4]

    // reduce: reduces an array to a single value
    const sum = numbers.reduce((acc, curr) => acc + curr, 0); // 15
    ```

5.  **Function Composition:**
    - Combining simple functions to build more complex ones. The output of one function becomes the input of the next.

    ```javascript
    const toUpperCase = str => str.toUpperCase();
    const addExclamation = str => str + "!";
    const greet = str => addExclamation(toUpperCase(str));

    console.log(greet("hello")); // "HELLO!"
    ```

## Benefits of Functional Programming:

- **Predictability:** Pure functions make code easier to understand and predict.
- **Testability:** Pure functions are easy to test in isolation.
- **Concurrency:** Immutability and lack of side effects make it easier to write concurrent and parallel code.
- **Modularity:** Encourages breaking down problems into smaller, reusable functions.

## What you will learn:

- The core principles of Functional Programming: pure functions, immutability, first-class functions, and higher-order functions.
- How to use common higher-order array methods (`map`, `filter`, `reduce`) to write declarative code.
- Understanding the benefits of adopting a functional programming style in JavaScript.
- Basic concepts of function composition.

## Further Reading:

- [MDN Web Docs: Functional programming](https://developer.mozilla.org/en-US/docs/Glossary/Functional_programming)
- [FreeCodeCamp: What is Functional Programming?](https://www.freecodecamp.org/news/what-is-functional-programming-in-javascript-and-how-to-use-it/)
- [JavaScript.info: Functional programming](https://javascript.info/functional-programming)