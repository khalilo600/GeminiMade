# 13 - Custom Hooks

Custom Hooks are a powerful feature in React that allow you to extract reusable stateful logic from components. They are JavaScript functions whose names start with "use" and that can call other Hooks. Custom Hooks enable you to share logic between components without sharing UI.

## Why Create Custom Hooks?

- **Reusability:** Extract complex logic (e.g., form handling, API fetching, local storage interaction) into a reusable function that can be used across multiple components.
- **Readability:** Keep your components cleaner and more focused on rendering UI, while the logic resides in custom Hooks.
- **Maintainability:** Centralize logic, making it easier to update and debug.
- **Avoid Prop Drilling:** Can sometimes simplify data flow by encapsulating logic that might otherwise require passing many props.

## How to Create a Custom Hook:

1.  **It's a JavaScript function.**
2.  **Its name starts with `use`** (e.g., `useToggle`, `useFetch`, `useLocalStorage`). This naming convention is crucial for React to recognize it as a Hook and apply the "Rules of Hooks" (only call Hooks at the top level, only call Hooks from React functions).
3.  **It can call other Hooks** (`useState`, `useEffect`, `useContext`, etc.).
4.  **It returns values** (state, functions, or anything else) that your component can use.

### Example: `useToggle` Hook

This hook manages a boolean state that can be toggled.

**`useToggle.js`:**
```jsx
import { useState, useCallback } from 'react';

function useToggle(initialState = false) {
  const [state, setState] = useState(initialState);

  // useCallback memoizes the toggle function, preventing unnecessary re-renders
  const toggle = useCallback(() => setState(prevState => !prevState), []);

  return [state, toggle];
}

export default useToggle;
```

**`App.js` (using `useToggle`):
```jsx
import React from 'react';
import useToggle from './useToggle';

function App() {
  const [isOn, toggle] = useToggle(false);

  return (
    <div>
      <button onClick={toggle}>
        {isOn ? 'ON' : 'OFF'}
      </button>
      <p>The light is {isOn ? 'on' : 'off'}.</p>
    </div>
  );
}

export default App;
```

### Example: `useLocalStorage` Hook

This hook allows you to store and retrieve state from `localStorage`.

**`useLocalStorage.js`:**
```jsx
import { useState, useEffect } from 'react';

function useLocalStorage(key, initialValue) {
  // State to store our value
  // Pass initial state function to useState so logic is only executed once
  const [storedValue, setStoredValue] = useState(() => {
    try {
      const item = window.localStorage.getItem(key);
      return item ? JSON.parse(item) : initialValue;
    } catch (error) {
      console.log(error);
      return initialValue;
    }
  });

  // useEffect to update local storage when the state changes
  useEffect(() => {
    try {
      window.localStorage.setItem(key, JSON.stringify(storedValue));
    } catch (error) {
      console.log(error);
    }
  }, [key, storedValue]); // Only re-run if key or storedValue changes

  return [storedValue, setStoredValue];
}

export default useLocalStorage;
```

**`App.js` (using `useLocalStorage`):
```jsx
import React from 'react';
import useLocalStorage from './useLocalStorage';

function App() {
  const [name, setName] = useLocalStorage('name', 'Alice');

  return (
    <div>
      <input
        type="text"
        value={name}
        onChange={e => setName(e.target.value)}
        placeholder="Enter your name"
      />
      <p>Hello, {name}!</p>
    </div>
  );
}

export default App;
```

## What you will learn:

- The concept and benefits of custom React Hooks.
- How to create your own reusable custom Hooks.
- Understanding the naming convention for custom Hooks (`use...`).
- Practical examples of custom Hooks like `useToggle` and `useLocalStorage`.
- How custom Hooks help in abstracting stateful logic from components.

## Further Reading:

- [React Official Docs: Building Your Own Hooks](https://react.dev/learn/reusing-logic-with-custom-hooks)
- [W3Schools: React Custom Hooks](https://www.w3schools.com/react/react_customhooks.asp)