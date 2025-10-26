# 13 - Modules

JavaScript modules allow you to break down your code into separate, reusable files. Each module can export functions, objects, or primitive values, and other modules can import them. This modular approach improves code organization, maintainability, and reusability, and helps prevent global scope pollution.

## Why Use Modules?

- **Maintainability:** Easier to manage and debug smaller, focused code units.
- **Reusability:** Components can be easily reused across different parts of an application or even in different projects.
- **Encapsulation:** Variables and functions defined within a module are private by default and not exposed to the global scope, preventing naming conflicts.
- **Dependency Management:** Clearly define what a module needs (`import`) and what it provides (`export`).

## ES6 Modules (`import` and `export`):

ES6 (ECMAScript 2015) introduced native support for modules using the `import` and `export` keywords. These are the standard for modern JavaScript development.

### Exporting:

There are two main types of exports:

1.  **Named Exports:** Export multiple values from a module.

    **`math.js`:**
    ```javascript
    export const add = (a, b) => a + b;
    export const subtract = (a, b) => a - b;

    export function multiply(a, b) {
      return a * b;
    }
    ```

2.  **Default Exports:** Export a single value (function, class, or object) as the main export of a module. A module can only have one default export.

    **`utils.js`:**
    ```javascript
    const capitalize = (str) => {
      if (!str) return '';
      return str.charAt(0).toUpperCase() + str.slice(1);
    };

    export default capitalize;
    ```

### Importing:

1.  **Named Imports:** Import specific named exports using their exact names.

    **`main.js`:**
    ```javascript
    import { add, subtract } from './math.js';
    import { multiply } from './math.js'; // Can be imported separately or with others

    console.log(add(10, 5));      // 15
    console.log(subtract(10, 5)); // 5
    console.log(multiply(4, 2));  // 8
    ```

2.  **Default Imports:** Import the default export. You can give it any name you like.

    **`main.js`:**
    ```javascript
    import myCapitalizeFunction from './utils.js';

    console.log(myCapitalizeFunction("hello")); // "Hello"
    ```

3.  **Importing all as an object:** Import all named exports into a single object.

    **`main.js`:**
    ```javascript
    import * as MathFunctions from './math.js';

    console.log(MathFunctions.add(2, 3)); // 5
    ```

## Using Modules in HTML:

To use ES6 modules in a browser, you need to add `type="module"` to your `<script>` tag.

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Modules Example</title>
</head>
<body>
    <script type="module" src="main.js"></script>
</body>
</html>
```

## CommonJS (Node.js Modules):

Before ES6 modules, Node.js used a different module system called CommonJS, which uses `require()` for importing and `module.exports` for exporting.

**`math-cjs.js`:**
```javascript
const add = (a, b) => a + b;
const subtract = (a, b) => a - b;

module.exports = {
  add,
  subtract
};
```

**`main-cjs.js`:**
```javascript
const { add, subtract } = require('./math-cjs.js');

console.log(add(20, 10));
```

## What you will learn:

- The benefits of modular JavaScript development.
- How to use ES6 `export` for named and default exports.
- How to use ES6 `import` for named, default, and all-as-object imports.
- How to include module-enabled JavaScript in HTML.
- A brief overview of CommonJS modules used in Node.js.

## Further Reading:

- [MDN Web Docs: JavaScript modules](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules)
- [W3Schools: JavaScript Modules](https://www.w3schools.com/js/js_modules.asp)