# 06 - Scope and Closures

Scope in JavaScript determines the accessibility of variables, objects, and functions from different parts of the code. Closures are a powerful feature that allows a function to remember and access its lexical scope even when that function is executed outside its lexical scope.

## Scope:

JavaScript has different types of scope:

1.  **Global Scope:** Variables declared outside any function or block have global scope. They can be accessed from anywhere in the code.

    ```javascript
    const globalVar = "I am global";

    function accessGlobal() {
      console.log(globalVar); // Accessible here
    }
    accessGlobal();
    console.log(globalVar); // Accessible here
    ```

2.  **Function/Local Scope:** Variables declared inside a function are locally scoped and can only be accessed within that function.

    ```javascript
    function localScopeExample() {
      const localVar = "I am local to the function";
      console.log(localVar);
    }
    localScopeExample();
    // console.log(localVar); // Error: localVar is not defined
    ```

3.  **Block Scope (with `let` and `const` - ES6+):** Variables declared with `let` and `const` inside a block `{}` (like an `if` statement or `for` loop) are block-scoped. They are not accessible outside that block.

    ```javascript
    if (true) {
      let blockVar = "I am block-scoped";
      console.log(blockVar);
    }
    // console.log(blockVar); // Error: blockVar is not defined
    ```

4.  **Lexical Scope:** The ability of a function scope to access variables from the parent scope (where the function was defined). This is also known as Static Scope.

## Closures:

A closure is the combination of a function bundled together (enclosed) with references to its surrounding state (the lexical environment). In simpler terms, a closure gives you access to an outer function's scope from an inner function.

### How Closures Work:

When `makeAdder` is called, it returns the `add` function. Even after `makeAdder` has finished executing, the `add` function retains access to `x` from `makeAdder`'s scope.

```javascript
function makeAdder(x) {
  return function(y) {
    return x + y;
  };
}

const add5 = makeAdder(5);
const add10 = makeAdder(10);

console.log(add5(2));  // Output: 7 (5 + 2)
console.log(add10(2)); // Output: 12 (10 + 2)
```

### Practical Applications of Closures:

- **Data Privacy/Encapsulation:** Creating private variables and methods.
- **Module Pattern:** Implementing modules before native ES6 modules were widely adopted.
- **Memoization:** Caching function results.
- **Event Handlers:** Retaining access to variables from an outer scope.

```javascript
function createCounter() {
  let count = 0; // This 'count' is captured by the closure
  return {
    increment: function() {
      count++;
      return count;
    },
    decrement: function() {
      count--;
      return count;
    },
    getCount: function() {
      return count;
    }
  };
}

const counter = createCounter();
console.log(counter.increment()); // 1
console.log(counter.increment()); // 2
console.log(counter.getCount());  // 2
console.log(counter.decrement()); // 1
// console.log(count); // Error: count is not defined outside the closure
```

## What you will learn:

- Understanding different types of scope: global, function, and block scope.
- The concept of lexical scope and how it influences variable accessibility.
- What closures are and how they allow inner functions to retain access to outer function's variables.
- Practical use cases for closures in JavaScript development.

## Further Reading:

- [MDN Web Docs: Scope](https://developer.mozilla.org/en-US/docs/Glossary/Scope)
- [MDN Web Docs: Closures](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Closures)
- [W3Schools: JavaScript Scope](https://www.w3schools.com/js/js_scope.asp)