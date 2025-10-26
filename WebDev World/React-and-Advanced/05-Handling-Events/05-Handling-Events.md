# 05 - Handling Events

Handling events in React is very similar to handling events on DOM elements, but with some syntactic differences. React's event system is cross-browser compatible and uses a synthetic event system that wraps the browser's native events.

## React Event System:

- **CamelCase Naming:** React events are named using camelCase, rather than lowercase (e.g., `onClick` instead of `onclick`).
- **JSX Event Handlers:** Event handlers are passed as functions (or references to functions) inside curly braces `{}` in JSX, rather than strings.
- **SyntheticEvent:** React wraps the browser's native event object into a `SyntheticEvent` object. This object has the same interface as the browser's native event, but it works identically across different browsers.

## Basic Event Handling:

```jsx
import React, { useState } from 'react';

function ButtonClicker() {
  const [message, setMessage] = useState("Click the button!");

  function handleClick() {
    setMessage("Button was clicked!");
    console.log("Button clicked!");
  }

  return (
    <div>
      <p>{message}</p>
      <button onClick={handleClick}>Click Me</button>
    </div>
  );
}

// Rendering the component (e.g., in App.js)
// function App() {
//   return <ButtonClicker />;
// }
```

## Passing Arguments to Event Handlers:

Sometimes you need to pass extra arguments to an event handler. This can be done in two ways:

1.  **Arrow Function in JSX (most common):**

    ```jsx
    function ItemList() {
      const items = ["Apple", "Banana", "Cherry"];

      function handleDelete(itemToDelete) {
        console.log(`Deleting item: ${itemToDelete}`);
        // Logic to remove item from state
      }

      return (
        <ul>
          {items.map(item => (
            <li key={item}>
              {item}
              <button onClick={() => handleDelete(item)}>Delete</button>
            </li>
          ))}
        </ul>
      );
    }
    ```

2.  **`Function.prototype.bind` (less common with functional components):**

    ```jsx
    // In a class component render method:
    // <button onClick={this.handleClick.bind(this, argument)}>
    ```

## Preventing Default Behavior:

Just like in plain JavaScript, you can prevent the default behavior of an event (e.g., form submission, link navigation) by calling `event.preventDefault()`.

```jsx
function MyForm() {
  function handleSubmit(event) {
    event.preventDefault(); // Prevents page reload
    console.log("Form submitted!");
    // Handle form data
  }

  return (
    <form onSubmit={handleSubmit}>
      <input type="text" />
      <button type="submit">Submit</button>
    </form>
  );
}
```

## Common Events in React:

React supports a wide range of events, categorized similarly to native DOM events:

-   **Clipboard Events:** `onCopy`, `onCut`, `onPaste`
-   **Composition Events:** `onCompositionEnd`, `onCompositionStart`, `onCompositionUpdate`
-   **Keyboard Events:** `onKeyDown`, `onKeyPress`, `onKeyUp`
-   **Focus Events:** `onFocus`, `onBlur`
-   **Form Events:** `onChange`, `onInput`, `onSubmit`
-   **Mouse Events:** `onClick`, `onDoubleClick`, `onMouseDown`, `onMouseEnter`, `onMouseLeave`, `onMouseMove`, `onMouseOut`, `onMouseOver`, `onMouseUp`
-   **Touch Events:** `onTouchCancel`, `onTouchEnd`, `onTouchMove`, `onTouchStart`
-   **UI Events:** `onScroll`
-   **Wheel Events:** `onWheel`
-   **Media Events:** `onAbort`, `onCanPlay`, `onEnded`, `onPlay`, `onPause`, etc.

## What you will learn:

- The basics of React's synthetic event system.
- How to attach event handlers to JSX elements.
- Passing arguments to event handler functions.
- Preventing default browser behavior for events.
- Common types of events available in React.

## Further Reading:

- [React Official Docs: Responding to Events](https://react.dev/learn/responding-to-events)
- [W3Schools: React Events](https://www.w3schools.com/react/react_events.asp)