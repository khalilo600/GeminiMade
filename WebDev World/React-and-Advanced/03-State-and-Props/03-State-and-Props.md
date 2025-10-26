# 03 - State and Props

`State` and `Props` are two fundamental concepts in React that govern how data flows through your components and how components manage their internal information. Understanding their differences and appropriate use is crucial for building dynamic React applications.

## Props (Properties):

- **Definition:** `Props` are arguments passed into React components. They are how data is passed from a parent component to a child component.
- **Read-Only:** Props are **read-only**. A child component should never modify the props it receives from its parent. Components should always render the same output for the same props.
- **Analogy:** Think of props as arguments to a function, or attributes to an HTML tag. The parent sets them, and the child uses them.

### Prop Flow:

```jsx
// ParentComponent.js
function ParentComponent() {
  const user = "Alice";
  return <ChildComponent name={user} message="Hello!" />;
}

// ChildComponent.js
function ChildComponent(props) {
  // props will be { name: "Alice", message: "Hello!" }
  return (
    <div>
      <p>Name: {props.name}</p>
      <p>Message: {props.message}</p>
    </div>
  );
}
```

### Destructuring Props:

For cleaner code, you can destructure props in the function signature:

```jsx
function ChildComponent({ name, message }) {
  return (
    <div>
      <p>Name: {name}</p>
      <p>Message: {message}</p>
    </div>
  );
}
```

## State:

- **Definition:** `State` is data that a component manages and can change over time. It represents the internal data of a component that might update in response to user actions, network responses, or other events.
- **Mutable (within the component):** Unlike props, state can be changed. When a component's state changes, React efficiently re-renders the component and its children.
- **Managed by Hooks (`useState`):** In modern functional components, state is managed using the `useState` Hook.

### `useState` Hook:

The `useState` Hook returns a pair: the current state value and a function that lets you update it.

```jsx
import React, { useState } from 'react';

function Counter() {
  // Declares a state variable 'count' initialized to 0.
  // 'setCount' is the function to update 'count'.
  const [count, setCount] = useState(0);

  return (
    <div>
      <p>You clicked {count} times</p>
      <button onClick={() => setCount(count + 1)}>
        Click me
      </button>
    </div>
  );
}
```

### Rules for State:

-   **Only call Hooks at the top level:** Don't call Hooks inside loops, conditions, or nested functions.
-   **Only call Hooks from React functions:** Call them from React functional components or custom Hooks.
-   **State updates are asynchronous:** React batches state updates for performance. Don't rely on state immediately after calling its setter function.
-   **Never modify state directly:** Always use the state setter function (e.g., `setCount(newCount)`) to update state. Directly modifying state (e.g., `count = 5`) will not trigger a re-render.

## Differences and When to Use Each:

| Feature     | Props                                    | State                                            |
| :---------- | :--------------------------------------- | :----------------------------------------------- |
| **Usage**   | Pass data from parent to child.          | Manage data internal to a component.             |
| **Mutable?**| Immutable (read-only by child).          | Mutable (can be changed by the component itself).|
| **Origin**  | Passed from outside a component.         | Managed internally by the component.             |
| **Update**  | Parent re-renders or passes new props.   | `useState` setter function.                      |

## What you will learn:

- The core concepts of `props` for passing data between components.
- The immutability of `props` and why it's important.
- The core concepts of `state` for managing dynamic data within a component.
- How to use the `useState` Hook in functional components to declare and update state.
- The rules and best practices for working with `state`.
- When to use `props` vs. `state` in your React applications.

## Further Reading:

- [React Official Docs: Passing Props to a Component](https://react.dev/learn/passing-props-to-a-component)
- [React Official Docs: State: A Component's Memory](https://react.dev/learn/state-a-component-memory)
- [W3Schools: React Props](https://www.w3schools.com/react/react_props.asp)
- [W3Schools: React State](https://www.w3schools.com/react/react_state.asp)