# 06 - Conditional Rendering

Conditional rendering in React allows you to render different elements or components based on certain conditions. This is a fundamental concept for creating dynamic user interfaces that adapt to application state, user permissions, or data availability.

## Methods for Conditional Rendering:

1.  **`if` Statement (Outside JSX):**
    - You can use standard JavaScript `if` statements outside of JSX to conditionally return different components or elements.

    ```jsx
    function Greeting(props) {
      const isLoggedIn = props.isLoggedIn;
      if (isLoggedIn) {
        return <h1>Welcome back!</h1>;
      } else {
        return <h1>Please sign up.</h1>;
      }
    }
    ```

2.  **Logical `&&` Operator (Inline JSX):**
    - If you want to render something only when a condition is true, and render nothing when it's false, you can use the logical `&&` operator. If the condition is `true`, the element after `&&` will be rendered.

    ```jsx
    function Mailbox(props) {
      const unreadMessages = props.unreadMessages;
      return (
        <div>
          <h1>Hello!</h1>
          {unreadMessages.length > 0 &&
            <h2>
              You have {unreadMessages.length} unread messages.
            </h2>
          }
        </div>
      );
    }
    ```

3.  **Ternary Operator (`condition ? true : false`) (Inline JSX):**
    - This is useful for conditionally rendering one of two elements. It's a concise way to express `if-else` logic within JSX.

    ```jsx
    function LoginButton(props) {
      return (
        props.isLoggedIn ?
          <button>Logout</button> :
          <button>Login</button>
      );
    }
    ```

4.  **Element Variables:**
    - You can declare a variable that will hold the element to be rendered, and then use `if` statements to conditionally assign different elements to that variable. Finally, render the variable inside JSX.

    ```jsx
    function UserGreeting(props) {
      return <h1>Welcome back!</h1>;
    }

    function GuestGreeting(props) {
      return <h1>Please sign up.</h1>;
    }

    function GreetingComponent(props) {
      const isLoggedIn = props.isLoggedIn;
      let greeting;
      if (isLoggedIn) {
        greeting = <UserGreeting />;
      } else {
        greeting = <GuestGreeting />;
      }
      return (
        <div>
          {greeting}
        </div>
      );
    }
    ```

5.  **Immediately Invoked Function Expressions (IIFE) (Less common, but possible):**
    - You can use an IIFE inside JSX to encapsulate more complex conditional logic.

    ```jsx
    function MyComponent(props) {
      return (
        <div>
          {(() => {
            if (props.isAdmin) {
              return <AdminPanel />;
            } else if (props.isUser) {
              return <UserDashboard />;
            } else {
              return <LoginPage />;
            }
          })()}
        </div>
      );
    }
    ```

## Preventing Component from Rendering:

To prevent a component from rendering, you can return `null` from its `render` method (for class components) or directly from the functional component.

```jsx
function WarningBanner(props) {
  if (!props.warn) {
    return null; // Component will not render anything
  }

  return (
    <div className="warning">
      Warning!
    </div>
  );
}
```

## What you will learn:

- The concept of conditional rendering in React.
- How to use `if` statements, logical `&&` operator, and the ternary operator for conditional rendering.
- Using element variables to conditionally render components.
- How to prevent a component from rendering by returning `null`.
- Choosing the appropriate conditional rendering method for different scenarios.

## Further Reading:

- [React Official Docs: Conditional Rendering](https://react.dev/learn/conditional-rendering)
- [W3Schools: React Conditional Rendering](https://www.w3schools.com/react/react_conditional_rendering.asp)