# 05 - Functions

Functions are one of the fundamental building blocks in JavaScript. A function is a set of statements that performs a task or calculates a value. They allow you to encapsulate code, make it reusable, and organize your programs.

## Defining Functions:

1.  **Function Declarations:** The traditional way to define a function. They are hoisted, meaning they can be called before they are defined in the code.

    ```javascript
    function greet(name) {
      return "Hello, " + name + "!";
    }

    console.log(greet("Alice")); // Output: Hello, Alice!
    ```

2.  **Function Expressions:** Define a function as part of an expression, typically assigned to a variable. They are not hoisted.

    ```javascript
    const sayHello = function(name) {
      return "Hello, " + name + "!";
    };

    console.log(sayHello("Bob")); // Output: Hello, Bob!
    ```

3.  **Arrow Functions (ES6+):** A more concise syntax for writing function expressions. They do not have their own `this` context, which makes them useful in certain situations.

    ```javascript
    const add = (a, b) => a + b;

    console.log(add(5, 3)); // Output: 8

    const multiply = (a, b) => {
      // Multi-line arrow function requires return statement
      return a * b;
    };
    ```

## Function Parameters and Arguments:

- **Parameters:** The named variables listed in the function definition.
- **Arguments:** The actual values passed to the function when it is called.

```javascript
function calculateSum(num1, num2) { // num1, num2 are parameters
  return num1 + num2;
}

calculateSum(10, 20); // 10, 20 are arguments
```

## Return Values:

Functions can return a value using the `return` statement. If no `return` statement is specified, the function implicitly returns `undefined`.

## Scope:

Variables defined inside a function are local to that function and cannot be accessed from outside (function scope).

```javascript
function myFunction() {
  let localVar = "I am local";
  console.log(localVar);
}
myFunction();
// console.log(localVar); // This would cause an error
```

## Callback Functions:

A callback function is a function passed into another function as an argument, which is then invoked inside the outer function to complete some kind of routine or action.

```javascript
function fetchData(callback) {
  // Simulate fetching data asynchronously
  setTimeout(() => {
    const data = "Some data from server";
    callback(data);
  }, 1000);
}

fetchData(function(data) {
  console.log("Data received: " + data);
});
```

## What you will learn:

- How to define functions using declarations, expressions, and arrow functions.
- Understanding the difference between parameters and arguments.
- How functions return values.
- The concept of function scope.
- Introduction to callback functions.

## Further Reading:

- [MDN Web Docs: Functions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions)
- [W3Schools: JavaScript Functions](https://www.w3schools.com/js/js_functions.asp)