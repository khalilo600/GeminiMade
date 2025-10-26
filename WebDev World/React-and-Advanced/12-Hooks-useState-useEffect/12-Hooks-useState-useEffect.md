# 12 - Hooks: useState & useEffect

React Hooks are functions that let you "hook into" React state and lifecycle features from functional components. They allow you to write functional components with state and side effects, eliminating the need for class components in most scenarios. The two most fundamental Hooks are `useState` and `useEffect`.

## `useState` Hook:

- **Purpose:** Allows functional components to manage state.
- **Usage:** `const [state, setState] = useState(initialState);`
    - `state`: The current value of the state.
    - `setState`: A function to update the state. When called, it triggers a re-render of the component.
    - `initialState`: The initial value of the state. Can be a primitive or an object.

```jsx
import React, { useState } from 'react';

function Counter() {
  const [count, setCount] = useState(0); // Initialize count to 0
  const [name, setName] = useState("Alice"); // Initialize name to "Alice"

  const increment = () => {
    setCount(prevCount => prevCount + 1); // Functional update for state
  };

  const changeName = (event) => {
    setName(event.target.value);
  };

  return (
    <div>
      <p>Count: {count}</p>
      <button onClick={increment}>Increment</button>

      <input type="text" value={name} onChange={changeName} />
      <p>Hello, {name}</p>
    </div>
  );
}
```

### Key points about `useState`:

-   **Multiple state variables:** You can use `useState` multiple times in a single component to declare multiple state variables.
-   **Functional updates:** When the new state depends on the previous state, pass a function to `setState` (e.g., `setCount(prevCount => prevCount + 1)`). This ensures you're working with the most up-to-date state.
-   **Immutability:** When updating objects or arrays in state, always create a new object/array instead of mutating the existing one.

    ```jsx
    // Bad: Mutating state directly
    // user.age = 31;
    // setUser(user);

    // Good: Creating a new object
    setUser(prevUser => ({ ...prevUser, age: 31 }));
    ```

## `useEffect` Hook:

- **Purpose:** Allows functional components to perform side effects (data fetching, subscriptions, manually changing the DOM) after every render.
- **Usage:** `useEffect(() => { /* side effect code */ }, [dependencies]);`
    - The first argument is a function containing the side effect logic.
    - The second argument (optional) is a dependency array. It controls when the effect re-runs.

```jsx
import React, { useState, useEffect } from 'react';

function DataFetcher() {
  const [data, setData] = useState(null);
  const [userId, setUserId] = useState(1);

  // Effect runs after every render if no dependency array
  // useEffect(() => {
  //   console.log("Component rendered or updated");
  // });

  // Effect runs only once after the initial render (like componentDidMount)
  useEffect(() => {
    console.log("Component mounted. Setting up subscription...");
    // Simulate a subscription
    const subscription = setInterval(() => console.log("Tick"), 1000);

    // Cleanup function (like componentWillUnmount)
    return () => {
      console.log("Component unmounted. Cleaning up subscription...");
      clearInterval(subscription);
    };
  }, []); // Empty dependency array

  // Effect runs when userId changes (like componentDidUpdate for userId)
  useEffect(() => {
    console.log(`Fetching data for user ${userId}...`);
    fetch(`https://jsonplaceholder.typicode.com/users/${userId}`)
      .then(response => response.json())
      .then(json => setData(json));

    // Optional cleanup for previous fetch (e.g., abort controller)
    return () => {
      console.log(`Cleanup for user ${userId}`);
    };
  }, [userId]); // Dependency array: re-run effect when userId changes

  return (
    <div>
      <h2>User Data</h2>
      <button onClick={() => setUserId(prevId => prevId + 1)}>Next User</button>
      {data ? (
        <div>
          <p>Name: {data.name}</p>
          <p>Email: {data.email}</p>
        </div>
      ) : (
        <p>Loading user data...</p>
      )}
    </div>
  );
}
```

### Key points about `useEffect`:

-   **No dependency array (`useEffect(() => { ... })`):** Runs after every render.
-   **Empty dependency array (`useEffect(() => { ... }, [])`):** Runs only once after the initial render and cleanup on unmount.
-   **With dependencies (`useEffect(() => { ... }, [dep1, dep2])`):** Runs after the initial render and whenever any of the dependencies change. Cleanup runs before the effect re-runs and on unmount.
-   **Cleanup function:** The function returned from `useEffect` is executed when the component unmounts or before the effect re-runs (if dependencies change). It's crucial for preventing memory leaks.

## What you will learn:

- The purpose and benefits of React Hooks.
- How to use the `useState` Hook to add state to functional components.
- Best practices for updating state with `useState` (functional updates, immutability).
- How to use the `useEffect` Hook to manage side effects in functional components.
- Controlling when `useEffect` runs using the dependency array.
- Implementing cleanup logic within `useEffect`.

## Further Reading:

- [React Official Docs: `useState` Hook](https://react.dev/reference/react/useState)
- [React Official Docs: `useEffect` Hook](https://react.dev/reference/react/useEffect)
- [W3Schools: React Hooks](https://www.w3schools.com/react/react_hooks.asp)