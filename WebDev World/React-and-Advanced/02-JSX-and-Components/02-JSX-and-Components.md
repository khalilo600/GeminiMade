# 02 - JSX and Components

JSX (JavaScript XML) is a syntax extension for JavaScript recommended by React. It allows you to write HTML-like code directly within your JavaScript files, making it easier to describe what the UI should look like. Components are the fundamental building blocks of any React application, encapsulating UI and logic.

## JSX (JavaScript XML):

- **What it is:** JSX is not HTML, nor is it a string. It's a syntax extension that gets transpiled (converted) into regular JavaScript function calls (e.g., `React.createElement()`) by tools like Babel.
- **Benefits:**
    - Makes UI code more readable and understandable.
    - Allows you to write markup and logic together in the same file.
    - React can show more useful error and warning messages.

### JSX Example:

```jsx
const name = "World";
const element = <h1>Hello, {name}!</h1>;

// This JSX is equivalent to:
// const element = React.createElement(
//   'h1',
//   null,
//   'Hello, ',
//   name,
//   '!'
// );
```

### JSX Rules:

1.  **Return a Single Root Element:** JSX expressions must have exactly one outermost element.

    ```jsx
    // Good
    const app = (
      <div>
        <h1>Title</h1>
        <p>Paragraph</p>
      </div>
    );

    // Bad (will cause an error)
    // const app = (
    //   <h1>Title</h1>
    //   <p>Paragraph</p>
    // );

    // Alternative: React Fragments (<>...</> or <React.Fragment>...</React.Fragment>)
    const appFragment = (
      <>
        <h1>Title</h1>
        <p>Paragraph</p>
      </>
    );
    ```

2.  **CamelCase for HTML Attributes:** HTML attributes become camelCase in JSX (e.g., `class` becomes `className`, `for` becomes `htmlFor`).

    ```jsx
    <label htmlFor="nameInput" className="form-label">Name:</label>
    <input id="nameInput" type="text" />
    ```

3.  **Self-Closing Tags:** HTML tags that don't have children must be self-closed (e.g., `<img />`, `<input />`, `<br />`).

4.  **JavaScript Expressions in JSX:** Use curly braces `{}` to embed JavaScript expressions within JSX.

    ```jsx
    const user = { firstName: "Jane", lastName: "Doe" };
    function formatName(user) {
      return user.firstName + ' ' + user.lastName;
    }

    const greeting = <h1>Hello, {formatName(user)}!</h1>;
    ```

## Components:

Components are independent, reusable pieces of UI. They take in arbitrary inputs (called "props") and return React elements describing what should appear on the screen.

### Types of Components:

1.  **Function Components (Recommended for modern React):**
    - JavaScript functions that accept a single `props` object argument and return React elements.

    ```jsx
    function Welcome(props) {
      return <h1>Hello, {props.name}</h1>;
    }
    ```

2.  **Class Components (Older style, less common in new code):**
    - ES6 classes that extend `React.Component` and have a `render()` method that returns React elements.

    ```jsx
    import React from 'react';

    class WelcomeClass extends React.Component {
      render() {
        return <h1>Hello, {this.props.name}</h1>;
      }
    }
    ```

### Rendering Components:

To render a component, you use it like an HTML tag in JSX.

```jsx
// App.js
import React from 'react';
import ReactDOM from 'react-dom/client';

function Welcome(props) {
  return <h1>Hello, {props.name}</h1>;
}

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(<Welcome name="Sara" />);
```

## What you will learn:

- The purpose and syntax of JSX for writing UI in React.
- Key rules for writing valid JSX (single root element, camelCase attributes, self-closing tags, embedding JS expressions).
- The concept of React components as reusable UI building blocks.
- How to create function components and render them to the DOM.

## Further Reading:

- [React Official Docs: Introducing JSX](https://react.dev/learn/writing-markup-with-jsx)
- [React Official Docs: Your First Component](https://react.dev/learn/your-first-component)
- [W3Schools: React JSX](https://www.w3schools.com/react/react_jsx.asp)