# 10 - Asynchronous JavaScript

JavaScript is single-threaded, meaning it can only execute one task at a time. However, many operations (like fetching data from a server, reading files, or timers) are time-consuming. Asynchronous JavaScript allows these long-running tasks to run in the background without blocking the main thread, ensuring the user interface remains responsive.

## The Problem with Synchronous Code:

If JavaScript executed everything synchronously, a long-running operation would freeze the browser, making the page unresponsive until the operation completes.

```javascript
// Synchronous (blocking) example - conceptual, as JS network requests are async by default
console.log("Start");
// Imagine this takes 5 seconds
// const data = fetchSync("https://api.example.com/data");
// console.log(data);
console.log("End");
// Output: Start -> (5 second pause) -> data -> End
```

## Asynchronous Solutions:

### 1. Callbacks:

Callbacks are functions passed as arguments to other functions, to be executed later when an asynchronous operation completes. This was the traditional way to handle async operations.

```javascript
console.log("Start");

function fetchData(callback) {
  setTimeout(() => {
    const data = "Data from server";
    callback(data);
  }, 2000); // Simulate 2-second network request
}

fetchData(function(data) {
  console.log("Received: " + data);
});

console.log("End");
// Output: Start -> End -> (2 seconds later) -> Received: Data from server
```

**Callback Hell:** Nested callbacks can lead to hard-to-read and maintain code.

### 2. Promises (ES6+):

Promises provide a cleaner and more manageable way to handle asynchronous operations, helping to avoid callback hell. A Promise represents the eventual completion (or failure) of an asynchronous operation and its resulting value.

- **States:** A Promise can be in one of three states:
    - `pending`: Initial state, neither fulfilled nor rejected.
    - `fulfilled`: Meaning that the operation completed successfully.
    - `rejected`: Meaning that the operation failed.

```javascript
console.log("Start");

function fetchDataPromise() {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      const success = true;
      if (success) {
        resolve("Data from server (Promise)");
      } else {
        reject("Error fetching data");
      }
    }, 2000);
  });
}

fetchDataPromise()
  .then(data => {
    console.log("Received: " + data);
  })
  .catch(error => {
    console.error("Error: " + error);
  })
  .finally(() => {
    console.log("Promise finished.");
  });

console.log("End");
```

### 3. Async/Await (ES2017+):

`async` and `await` are built on Promises and make asynchronous code look and behave more like synchronous code, making it even easier to read and write.

- An `async` function always returns a Promise.
- The `await` keyword can only be used inside an `async` function. It makes the function pause its execution until the Promise settles (fulfills or rejects) and resumes execution after the Promise is settled.

```javascript
console.log("Start");

async function getAndProcessData() {
  try {
    const data = await fetchDataPromise(); // Pauses here until Promise resolves
    console.log("Processed: " + data.toUpperCase());
    const moreData = await anotherAsyncOperation(data);
    console.log("More processed data: " + moreData);
  } catch (error) {
    console.error("Caught error: " + error);
  } finally {
    console.log("Async function finished.");
  }
}

getAndProcessData();

console.log("End");
// Output: Start -> End -> (2 seconds later) -> Processed: DATA FROM SERVER (PROMISE) -> Async function finished.
```

## What you will learn:

- The concept of asynchronous programming in JavaScript.
- Understanding the limitations of synchronous execution.
- How to use callbacks to handle asynchronous operations.
- Mastering Promises for cleaner asynchronous code.
- Simplifying asynchronous workflows with `async/await`.

## Further Reading:

- [MDN Web Docs: Asynchronous JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Asynchronous)
- [MDN Web Docs: Using Promises](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)
- [MDN Web Docs: async function](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/async_function)