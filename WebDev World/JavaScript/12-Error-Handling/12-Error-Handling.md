# 12 - Error Handling

Error handling is a crucial aspect of robust JavaScript development. It involves anticipating, detecting, and responding to errors that may occur during program execution, preventing your application from crashing and providing a better user experience.

## Types of Errors:

- **Syntax Errors:** Errors in the code's grammar, caught by the JavaScript engine before execution (e.g., missing a parenthesis).
- **Runtime Errors (Exceptions):** Errors that occur during the execution of the code (e.g., trying to access a property of `null`, network errors, division by zero).
- **Logical Errors:** Errors in the program's logic that lead to incorrect results but don't necessarily cause the program to crash.

## `try...catch...finally` Statement:

The `try...catch...finally` statement allows you to test a block of code for errors, handle them gracefully, and execute code regardless of whether an error occurred.

- **`try` block:** Contains the code that might throw an error.
- **`catch` block:** Contains the code to be executed if an error occurs in the `try` block. It receives an `error` object as an argument.
- **`finally` block:** Contains code that will always be executed, regardless of whether an error occurred or was caught.

```javascript
function divide(a, b) {
  try {
    if (b === 0) {
      throw new Error("Division by zero is not allowed.");
    }
    return a / b;
  } catch (error) {
    console.error("An error occurred: " + error.message);
    return null; // Or re-throw the error, or return a default value
  } finally {
    console.log("Division attempt finished.");
  }
}

console.log(divide(10, 2)); // Output: 5, then "Division attempt finished."
console.log(divide(10, 0)); // Output: "An error occurred: Division by zero is not allowed.", then "Division attempt finished.", then null
```

## The `Error` Object:

When an error occurs, JavaScript creates an `Error` object. This object typically has two main properties:

- **`name`:** The type of error (e.g., `ReferenceError`, `TypeError`, `RangeError`, `SyntaxError`).
- **`message`:** A human-readable description of the error.

## `throw` Statement:

The `throw` statement allows you to create custom errors. When an error is thrown, the normal flow of execution is interrupted, and control is passed to the nearest `catch` block.

```javascript
function validateAge(age) {
  if (age < 0 || age > 120) {
    throw new RangeError("Age must be between 0 and 120.");
  }
  console.log("Age is valid.");
}

try {
  validateAge(150);
} catch (error) {
  if (error instanceof RangeError) {
    console.error("Validation Error: " + error.message);
  } else {
    console.error("Unknown Error: " + error.message);
  }
}
```

## Best Practices for Error Handling:

- **Don't suppress errors:** Always log or display errors appropriately.
- **Be specific:** Catch specific types of errors when possible.
- **Provide user-friendly messages:** Translate technical errors into understandable messages for the end-user.
- **Use `finally` for cleanup:** Ensure resources are released or connections are closed.
- **Asynchronous Error Handling:** Remember to handle errors in Promises (`.catch()`) and `async/await` (`try...catch`).

## What you will learn:

- The importance of error handling in JavaScript applications.
- Different types of errors you might encounter.
- How to use the `try...catch...finally` statement to manage errors.
- Creating and throwing custom errors with the `throw` statement.
- Best practices for effective error handling.

## Further Reading:

- [MDN Web Docs: Error handling and debugging](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Control_flow_and_error_handling#Error_handling)
- [W3Schools: JavaScript Errors](https://www.w3schools.com/js/js_errors.asp)