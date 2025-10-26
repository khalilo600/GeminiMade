# 07 - Arrays and Objects

Arrays and Objects are fundamental data structures in JavaScript used to store collections of data. They allow you to organize complex information in a structured way.

## Arrays:

An array is a special variable that can hold more than one value. Arrays are zero-indexed, meaning the first element is at index 0.

### Creating Arrays:

```javascript
// Using array literal (most common)
const fruits = ["Apple", "Banana", "Cherry"];

// Using the Array constructor (less common)
const cars = new Array("Ford", "BMW", "Audi");
```

### Accessing Array Elements:

```javascript
console.log(fruits[0]); // Output: "Apple"
console.log(cars[1]);   // Output: "BMW"
```

### Modifying Arrays:

```javascript
fruits[1] = "Orange"; // fruits is now ["Apple", "Orange", "Cherry"]
fruits.push("Grape"); // Add element to the end
fruits.pop();         // Remove last element
fruits.unshift("Mango"); // Add element to the beginning
fruits.shift();        // Remove first element
```

### Array Properties and Methods:

- `length`: Returns the number of elements in an array.
- `toString()`: Converts an array to a string.
- `join()`: Joins all elements of an array into a string.
- `concat()`: Merges two or more arrays.
- `slice(start, end)`: Returns a shallow copy of a portion of an array into a new array object.
- `splice(index, howmany, item1, ...)`: Changes the contents of an array by removing or replacing existing elements and/or adding new elements.
- `forEach()`, `map()`, `filter()`, `reduce()`: Higher-order functions for iteration and transformation (covered in more detail later).

## Objects:

An object is a standalone entity, with properties and types. In JavaScript, almost everything is an object. Objects are used to store collections of key-value pairs.

### Creating Objects:

```javascript
// Using object literal (most common)
const person = {
  firstName: "John",
  lastName: "Doe",
  age: 30,
  isStudent: false,
  hobbies: ["reading", "hiking"],
  address: {
    street: "123 Main St",
    city: "Anytown"
  },
  greet: function() {
    return "Hello, my name is " + this.firstName;
  }
};
```

### Accessing Object Properties:

- **Dot notation (preferred):**
  ```javascript
  console.log(person.firstName); // Output: "John"
  ```

- **Bracket notation (useful for dynamic property names or properties with special characters):**
  ```javascript
  console.log(person["lastName"]); // Output: "Doe"
  let propName = "age";
  console.log(person[propName]);  // Output: 30
  ```

### Modifying Objects:

```javascript
person.age = 31; // Update property
person.job = "Developer"; // Add new property
delete person.isStudent; // Delete property
```

### Object Methods:

- **`Object.keys()`:** Returns an array of a given object's own enumerable property names.
- **`Object.values()`:** Returns an array of a given object's own enumerable property values.
- **`Object.entries()`:** Returns an array of a given object's own enumerable string-keyed property `[key, value]` pairs.

## What you will learn:

- How to declare and manipulate arrays in JavaScript.
- Common array methods for adding, removing, and accessing elements.
- How to create and manage objects with key-value pairs.
- Accessing and modifying object properties using dot and bracket notation.
- Basic object methods.

## Further Reading:

- [MDN Web Docs: Arrays](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array)
- [MDN Web Docs: Objects](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object)
- [W3Schools: JavaScript Arrays](https://www.w3schools.com/js/js_arrays.asp)
- [W3Schools: JavaScript Objects](https://www.w3schools.com/js/js_objects.asp)