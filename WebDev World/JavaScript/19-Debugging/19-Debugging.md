# 19 - Debugging

Debugging is the process of finding and resolving defects or problems within a computer program. In JavaScript, effective debugging is crucial for identifying why your code isn't behaving as expected and fixing those issues. This module will cover common debugging techniques and tools.

## Common Debugging Techniques:

1.  **`console.log()`:**
    - The simplest and most common debugging tool. You can print values of variables, messages, or objects to the browser's developer console to understand the program's flow and state.

    ```javascript
    let count = 0;
    console.log("Before loop, count:", count);
    for (let i = 0; i < 3; i++) {
      count++;
      console.log("Inside loop, i:", i, "count:", count);
    }
    console.log("After loop, final count:", count);
    ```

    - Other `console` methods:
        - `console.warn()`: For warnings.
        - `console.error()`: For errors.
        - `console.info()`: For informational messages.
        - `console.table()`: To display tabular data.
        - `console.time()` / `console.timeEnd()`: To measure execution time.

2.  **Browser Developer Tools (DevTools):**
    - Modern web browsers come with powerful built-in developer tools that are indispensable for debugging. Key features include:
        - **Elements Tab:** Inspect and modify HTML and CSS in real-time.
        - **Console Tab:** View `console.log` output, errors, and execute JavaScript code.
        - **Sources Tab (Debugger):** Set breakpoints, step through code, inspect variables, and analyze the call stack.
        - **Network Tab:** Monitor network requests, responses, and performance.
        - **Application Tab:** Inspect local storage, session storage, cookies, and service workers.

3.  **Breakpoints:**
    - A breakpoint is an intentional stopping or pausing place in a program, put in place for debugging purposes. When execution hits a breakpoint, it pauses, allowing you to inspect the program's state.
    - You can set breakpoints directly in the Sources tab of DevTools or by using the `debugger` keyword in your code.

    ```javascript
    function calculateSum(a, b) {
      let result = a + b;
      debugger; // Execution will pause here if DevTools is open
      return result;
    }
    ```

4.  **Stepping Through Code:**
    - Once paused at a breakpoint, you can control the execution flow:
        - **Step Over:** Execute the current line and move to the next, without stepping into function calls.
        - **Step Into:** Execute the current line and step into any function calls on that line.
        - **Step Out:** Step out of the current function and continue execution until the calling function.
        - **Resume Script Execution:** Continue running the script until the next breakpoint or the end of the script.

5.  **Inspecting Variables and Call Stack:**
    - While paused, you can hover over variables in your code to see their current values, or inspect them in the "Scope" panel.
    - The "Call Stack" panel shows the sequence of function calls that led to the current point of execution.

## Common Debugging Scenarios:

- **Syntax Errors:** Often caught by your editor or browser console. Check for typos, unmatched parentheses/braces.
- **Reference Errors:** Variable or function not defined. Check spelling, scope, and if the script is loaded correctly.
- **Type Errors:** Operation performed on an inappropriate type (e.g., calling a method on `undefined`). Use `console.log(typeof variable)`.
- **Logic Errors:** Code runs without error but produces incorrect results. Use breakpoints and `console.log` to trace variable values and execution flow.

## What you will learn:

- The importance of debugging in JavaScript development.
- How to effectively use `console.log()` and its variations.
- Navigating and utilizing the key features of browser developer tools for debugging.
- Setting and managing breakpoints to pause code execution.
- Stepping through code and inspecting variables and the call stack.
- Strategies for diagnosing common types of JavaScript errors.

## Further Reading:

- [MDN Web Docs: Debugging JavaScript](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/First_steps/Debugging_JavaScript)
- [Google Chrome DevTools: Get Started](https://developer.chrome.com/docs/devtools/)
- [W3Schools: JavaScript Debugging](https://www.w3schools.com/js/js_debugging.asp)