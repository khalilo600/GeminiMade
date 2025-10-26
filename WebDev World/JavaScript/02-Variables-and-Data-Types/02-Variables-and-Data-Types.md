# 02 - Variables and Data Types

Variables are containers for storing data values. In JavaScript, you can declare variables using `var`, `let`, and `const`. Data types classify the kind of values that variables can hold.

## Declaring Variables:

- **`var`:** (Legacy) Declares a variable, optionally initializing it to a value. `var` declarations are globally scoped or function/locally scoped. They are hoisted to the top of their scope.

  ```javascript
  var greeting = "Hello";
  ```

- **`let`:** (ES6+) Declares a block-scoped local variable, optionally initializing it to a value. `let` is not hoisted.

  ```javascript
  let count = 0;
  ```

- **`const`:** (ES6+) Declares a block-scoped, read-only named constant. `const` variables must be initialized at declaration and cannot be reassigned. For objects and arrays, their *contents* can still be modified.

  ```javascript
  const PI = 3.14159;
  const user = { name: "Alice" };
  user.name = "Bob"; // This is allowed
  // PI = 3.0; // This would cause an error
  ```

## JavaScript Data Types:

JavaScript has several data types, categorized into primitive and non-primitive (object) types.

### Primitive Data Types:

1.  **`String`:** Represents textual data (e.g., `"Hello, World!"`, `'JavaScript'`).

    ```javascript
    let name = "John Doe";
    ```

2.  **`Number`:** Represents both integer and floating-point numbers (e.g., `10`, `3.14`, `-5`).

    ```javascript
    let age = 30;
    let price = 19.99;
    ```

3.  **`Boolean`:** Represents a logical entity and can have two values: `true` or `false`.

    ```javascript
    let isActive = true;
    let hasPermission = false;
    ```

4.  **`Undefined`:** A variable that has been declared but not assigned a value. It's also the default value of function parameters that are not provided.

    ```javascript
    let city; // city is undefined
    ```

5.  **`Null`:** Represents the intentional absence of any object value. It is a primitive value.

    ```javascript
    let car = null; // car is explicitly empty
    ```

6.  **`Symbol`:** (ES6+) A unique and immutable primitive value, often used as object property keys.

    ```javascript
    const id = Symbol('id');
    ```

7.  **`BigInt`:** (ES2020+) Represents whole numbers larger than 2^53 - 1.

    ```javascript
    const largeNumber = 1234567890123456789012345678901234567890n;
    ```

### Non-Primitive Data Type:

1.  **`Object`:** A collection of properties, where each property has a name (or key) and a value. Arrays and functions are also types of objects.

    ```javascript
    let person = {
      firstName: "Jane",
      lastName: "Doe",
      age: 25
    };

    let colors = ["red", "green", "blue"]; // Array is an object

    function greet() { // Function is an object
      console.log("Hello!");
    }
    ```

## Type Coercion:

JavaScript is a dynamically typed language, meaning variable types are determined at runtime. It also performs type coercion, automatically converting data types when operations are performed between different types.

```javascript
let x = 5 + "5"; // x is "55" (number to string coercion)
let y = 5 * "5"; // y is 25 (string to number coercion)
```

## What you will learn:

- How to declare variables using `var`, `let`, and `const`.
- The differences in scope and mutability between `var`, `let`, and `const`.
- Understanding the various primitive data types in JavaScript.
- Working with the `Object` data type, including arrays and functions.
- Basic concepts of type coercion.

## Further Reading:

- [MDN Web Docs: Variables](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types#Declarations)
- [MDN Web Docs: JavaScript data types](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Data_structures)
- [W3Schools: JavaScript Variables](https://www.w3schools.com/js/js_variables.asp)
- [W3Schools: JavaScript Data Types](https://www.w3schools.com/js/js_datatypes.asp)