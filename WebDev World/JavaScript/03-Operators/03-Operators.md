# 03 - Operators

Operators in JavaScript are symbols that perform operations on one or more values (operands) and return a result. They are fundamental for performing calculations, making comparisons, and controlling program flow.

## Types of Operators:

1.  **Assignment Operators:** Assign values to variables.
    - `=` (assignment)
    - `+=`, `-=`, `*=`, `/=`, `%=` (compound assignment)

    ```javascript
    let x = 10;
    x += 5; // x is now 15 (x = x + 5)
    ```

2.  **Arithmetic Operators:** Perform mathematical calculations.
    - `+` (addition)
    - `-` (subtraction)
    - `*` (multiplication)
    - `/` (division)
    - `%` (modulus - remainder of division)
    - `**` (exponentiation - ES2016)
    - `++` (increment)
    - `--` (decrement)

    ```javascript
    let a = 10;
    let b = 3;
    let sum = a + b; // 13
    let remainder = a % b; // 1
    a++; // a is now 11
    ```

3.  **Comparison Operators:** Compare two values and return a boolean (`true` or `false`).
    - `==` (equal value)
    - `===` (equal value and equal type - strict equality)
    - `!=` (not equal value)
    - `!==` (not equal value or not equal type - strict inequality)
    - `>` (greater than)
    - `<` (less than)
    - `>=` (greater than or equal to)
    - `<=` (less than or equal to)

    ```javascript
    console.log(5 == "5");   // true (loose equality, type coercion)
    console.log(5 === "5");  // false (strict equality, no type coercion)
    console.log(10 > 5);    // true
    ```

4.  **Logical Operators:** Combine boolean values and return a boolean.
    - `&&` (logical AND)
    - `||` (logical OR)
    - `!` (logical NOT)

    ```javascript
    let isAdult = true;
    let hasLicense = false;
    console.log(isAdult && hasLicense); // false
    console.log(isAdult || hasLicense); // true
    console.log(!isAdult);             // false
    ```

5.  **String Operators:** Primarily the `+` operator for concatenation.

    ```javascript
    let firstName = "John";
    let lastName = "Doe";
    let fullName = firstName + " " + lastName; // "John Doe"
    ```

6.  **Ternary (Conditional) Operator:** A shorthand for an `if-else` statement.
    - `condition ? expressionIfTrue : expressionIfFalse`

    ```javascript
    let age = 20;
    let status = (age >= 18) ? "Adult" : "Minor"; // "Adult"
    ```

7.  **Type Operators:**
    - `typeof`: Returns the type of a variable.
    - `instanceof`: Checks if an object is an instance of a particular class.

    ```javascript
    console.log(typeof 10);        // "number"
    console.log(typeof "hello");   // "string"
    console.log([] instanceof Array); // true
    ```

## Operator Precedence:

Operators have a defined order of precedence, similar to mathematics (e.g., multiplication before addition). Parentheses `()` can be used to override precedence.

```javascript
let result = 5 + 3 * 2; // 11 (3 * 2 is evaluated first)
let resultWithParentheses = (5 + 3) * 2; // 16 (5 + 3 is evaluated first)
```

## What you will learn:

- Understanding the different categories of JavaScript operators.
- How to use assignment, arithmetic, comparison, and logical operators.
- The difference between loose (`==`) and strict (`===`) equality.
- Applying the ternary operator for concise conditional logic.
- Basic understanding of operator precedence.

## Further Reading:

- [MDN Web Docs: Expressions and operators](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators)
- [W3Schools: JavaScript Operators](https://www.w3schools.com/js/js_operators.asp)