# 11 - State Management with Context

As React applications grow, passing data (props) down through many levels of nested components (prop drilling) can become cumbersome. React's Context API provides a way to share values like user authentication, theme, or preferred language between components without having to explicitly pass a prop through every level of the tree.

## What is Context API?

Context provides a way to pass data through the component tree without having to pass props down manually at every level. It's designed to share data that can be considered "global" for a tree of React components, such as the current authenticated user, theme, or preferred language.

## When to Use Context:

Context is best used for data that is truly "global" to an application or a large part of it. It is **not** a replacement for `props` for every component. For most cases, you should still use props and component composition.

Common use cases:
- Theming (light/dark mode)
- User authentication status
- Language preferences
- Global state management (though for very complex global state, libraries like Redux might be more suitable).

## Key Components of Context API:

1.  **`React.createContext()`:**
    - Creates a Context object. It returns an object with a `Provider` and a `Consumer` component.
    - Takes a `defaultValue` argument, which is used when a component consumes the context without a matching `Provider` above it in the tree.

    ```jsx
    // theme-context.js
    import React from 'react';

    const ThemeContext = React.createContext('light'); // Default value is 'light'

    export default ThemeContext;
    ```

2.  **`Context.Provider`:**
    - Every Context object comes with a Provider React component that allows consuming components to subscribe to context changes.
    - It accepts a `value` prop to be passed to consuming components that are descendants of this Provider.
    - A Provider can be nested inside other Providers to override values deeper down the tree.

    ```jsx
    // App.js
    import React, { useState } from 'react';
    import ThemeContext from './theme-context';
    import Toolbar from './Toolbar';

    function App() {
      const [theme, setTheme] = useState('light');

      const toggleTheme = () => {
        setTheme(prevTheme => (prevTheme === 'light' ? 'dark' : 'light'));
      };

      return (
        <ThemeContext.Provider value={theme}> {/* Provide the current theme value */}
          <button onClick={toggleTheme}>Toggle Theme</button>
          <Toolbar />
        </ThemeContext.Provider>
      );
    }
    ```

3.  **`useContext` Hook (Recommended for functional components):**
    - The `useContext` Hook lets you subscribe to context changes in a functional component. It takes a Context object (the value returned from `React.createContext`) and returns the current context `value` for that context.

    ```jsx
    // ThemedButton.js
    import React, { useContext } from 'react';
    import ThemeContext from './theme-context';

    function ThemedButton() {
      const theme = useContext(ThemeContext); // Consume the context value

      const buttonStyle = {
        background: theme === 'dark' ? '#333' : '#eee',
        color: theme === 'dark' ? 'white' : 'black',
        padding: '10px 20px',
        border: 'none',
        borderRadius: '5px',
        cursor: 'pointer',
      };

      return (
        <button style={buttonStyle}>
          I am a {theme} button
        </button>
      );
    }

    export default ThemedButton;
    ```

4.  **`Context.Consumer` (Older method for class components):**
    - A React component that subscribes to context changes. It requires a function as a child.

    ```jsx
    // ThemedButtonClass.js (for class components)
    import React from 'react';
    import ThemeContext from './theme-context';

    class ThemedButtonClass extends React.Component {
      render() {
        return (
          <ThemeContext.Consumer>
            {theme => (
              <button style={{
                background: theme === 'dark' ? '#333' : '#eee',
                color: theme === 'dark' ? 'white' : 'black',
              }}>
                I am a {theme} button (Class)
              </button>
            )}
          </ThemeContext.Consumer>
        );
      }
    }
    ```

## What you will learn:

- The problem of "prop drilling" and how Context API solves it.
- The core components of React Context API: `createContext`, `Provider`, and `useContext`.
- How to create and provide global data to a component tree.
- How to consume context values in functional components using the `useContext` Hook.
- When to appropriately use Context API for state management.

## Further Reading:

- [React Official Docs: Passing Data with Context](https://react.dev/learn/passing-props-to-a-component#passing-props-with-a-context)
- [React Official Docs: `useContext` Hook](https://react.dev/reference/react/useContext)
- [W3Schools: React Context](https://www.w3schools.com/react/react_context.asp)