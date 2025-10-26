# 04 - Control Flow

Control flow statements in JavaScript dictate the order in which instructions are executed. They allow your program to make decisions, repeat actions, and jump to different parts of the code based on conditions.

## Conditional Statements:

Conditional statements execute different actions based on different conditions.

1.  **`if`, `else if`, `else`:** Executes a block of code if a specified condition is true. If the condition is false, another block of code can be executed.

    ```javascript
    let temperature = 25;

    if (temperature > 30) {
      console.log("It's hot!");
    } else if (temperature > 20) {
      console.log("It's warm.");
    } else {
      console.log("It's cool.");
    }
    ```

2.  **`switch`:** Evaluates an expression, matching the expression's value to a `case` clause, and executes statements associated with that `case`. It's often used as an alternative to long `if-else if` chains.

    ```javascript
    let day = "Monday";

    switch (day) {
      case "Monday":
        console.log("Start of the week.");
        break;
      case "Friday":
        console.log("End of the week!");
        break;
      default:
        console.log("Mid-week.");
    }
    ```

## Loop Statements:

Loop statements execute a block of code a number of times, or until a certain condition is met.

1.  **`for` loop:** Repeats a block of code a specified number of times.

    ```javascript
    for (let i = 0; i < 5; i++) {
      console.log("Iteration: " + i);
    }
    ```

2.  **`while` loop:** Repeats a block of code as long as a specified condition is true.

    ```javascript
    let count = 0;
    while (count < 3) {
      console.log("Count: " + count);
      count++;
    }
    ```

3.  **`do...while` loop:** Similar to `while`, but the block of code is executed at least once, and then the condition is checked.

    ```javascript
    let i = 0;
    do {
      console.log("Do-while iteration: " + i);
      i++;
    } while (i < 0); // This will run once even though i < 0 is false
    ```

4.  **`for...in` loop:** Iterates over the enumerable properties of an object.

    ```javascript
    const person = { name: "Alice", age: 30 };
    for (let key in person) {
      console.log(key + ": " + person[key]);
    }
    ```

5.  **`for...of` loop:** (ES6+) Iterates over iterable objects (like arrays, strings, maps, sets, etc.).

    ```javascript
    const colors = ["red", "green", "blue"];
    for (let color of colors) {
      console.log(color);
    }
    ```

## Jump Statements:

Jump statements allow you to transfer control to another part of the program.

- **`break`:** Terminates the current loop or `switch` statement.

  ```javascript
  for (let i = 0; i < 10; i++) {
    if (i === 5) {
      break; // Exit the loop when i is 5
    }
    console.log(i);
  }
  ```

- **`continue`:** Skips the current iteration of a loop and continues with the next iteration.

  ```javascript
  for (let i = 0; i < 5; i++) {
    if (i === 2) {
      continue; // Skip iteration when i is 2
    }
    console.log(i);
  }
  // Output: 0, 1, 3, 4
  ```

## What you will learn:

- How to use `if`, `else if`, and `else` for conditional execution.
- Implementing `switch` statements for multiple choice conditions.
- Mastering `for`, `while`, and `do...while` loops for repetitive tasks.
- Iterating over objects and iterables using `for...in` and `for...of`.
- Controlling loop execution with `break` and `continue`.

## Further Reading:

- [MDN Web Docs: Control flow and error handling](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Control_flow_and_error_handling)
- [W3Schools: JavaScript If...Else Statements](https://www.w3schools.com/js/js_if_else.asp)
- [W3Schools: JavaScript Loops](https://www.w3schools.com/js/js_loop_for.asp)