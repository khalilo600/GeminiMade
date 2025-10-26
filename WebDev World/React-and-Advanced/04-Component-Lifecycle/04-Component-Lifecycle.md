# 04 - Component Lifecycle

In React, components go through a "lifecycle" of phases: mounting (being created and inserted into the DOM), updating (re-rendering due to prop or state changes), and unmounting (being removed from the DOM). Understanding these lifecycle phases is crucial for managing side effects, optimizing performance, and ensuring proper resource management.

## Lifecycle Phases (for Class Components - conceptual understanding):

While modern React primarily uses Hooks for managing side effects in functional components, understanding the class component lifecycle methods provides a good mental model for how React components behave over time.

1.  **Mounting (Component Creation):**
    - `constructor()`: Called before the component is mounted. Used for initializing state and binding event handlers.
    - `static getDerivedStateFromProps()`: Called before `render()` on both initial mount and subsequent updates. Used to update state based on prop changes.
    - `render()`: The only required method in a class component. Returns JSX to be rendered to the DOM.
    - `componentDidMount()`: Called immediately after the component is mounted (inserted into the DOM). Ideal for network requests, DOM manipulation, and setting up subscriptions.

2.  **Updating (Component Re-render):**
    - `static getDerivedStateFromProps()`: (Same as above)
    - `shouldComponentUpdate()`: Called before re-rendering. Can be used for performance optimization by preventing unnecessary re-renders.
    - `render()`: (Same as above)
    - `getSnapshotBeforeUpdate()`: Called right before the changes from the virtual DOM are about to be reflected in the actual DOM. Useful for capturing scroll position, etc.
    - `componentDidUpdate()`: Called immediately after updating occurs. Good for network requests based on prop/state changes, or DOM operations after update.

3.  **Unmounting (Component Removal):**
    - `componentWillUnmount()`: Called immediately before a component is unmounted and destroyed. Ideal for performing cleanup (e.g., invalidating timers, canceling network requests, cleaning up subscriptions).

## Lifecycle in Functional Components (with Hooks):

Functional components use **Hooks** to manage state and side effects, effectively replacing the lifecycle methods of class components.

### `useEffect` Hook:

The `useEffect` Hook lets you perform side effects in functional components. It serves the purpose of `componentDidMount`, `componentDidUpdate`, and `componentWillUnmount` combined.

```jsx
import React, { useState, useEffect } from 'react';

function Timer() {
  const [count, setCount] = useState(0);

  // Runs after every render (like componentDidMount and componentDidUpdate)
  useEffect(() => {
    document.title = `Count: ${count}`;
  });

  // Runs only once after the initial render (like componentDidMount)
  useEffect(() => {
    console.log("Component mounted!");
    // Cleanup function (like componentWillUnmount)
    return () => {
      console.log("Component unmounted!");
    };
  }, []); // Empty dependency array means it runs once on mount and cleanup on unmount

  // Runs when 'count' changes (like componentDidUpdate for a specific prop/state)
  useEffect(() => {
    console.log("Count has changed:", count);
  }, [count]); // Runs when count changes

  return (
    <div>
      <p>Count: {count}</p>
      <button onClick={() => setCount(count + 1)}>Increment</button>
    </div>
  );
}
```

## What you will learn:

- The different phases of a React component's lifecycle: mounting, updating, and unmounting.
- The conceptual understanding of class component lifecycle methods.
- How the `useEffect` Hook in functional components handles side effects and lifecycle events.
- How to use the dependency array in `useEffect` to control when effects run.
- Best practices for performing data fetching, DOM manipulation, and cleanup using `useEffect`.

## Further Reading:

- [React Official Docs: Lifecycle of Reactive Effects](https://react.dev/learn/lifecycle-of-reactive-effects)
- [React Official Docs: Using the Effect Hook](https://react.dev/reference/react/useEffect)
- [W3Schools: React Lifecycle](https://www.w3schools.com/react/react_lifecycle.asp)