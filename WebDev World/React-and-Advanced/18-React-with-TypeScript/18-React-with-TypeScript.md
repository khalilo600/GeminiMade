# 18 - React with TypeScript

TypeScript is a strongly typed superset of JavaScript that compiles to plain JavaScript. Integrating TypeScript with React brings the benefits of static typing to your components, making your code more robust, easier to debug, and more maintainable, especially in larger applications.

## Why Use TypeScript with React?

-   **Type Safety:** Catches common errors (e.g., typos, incorrect prop types) at compile time rather than runtime.
-   **Improved Readability:** Clearly defines the expected types of props, state, and other variables, making code easier to understand.
-   **Better Developer Experience:** Enhanced autocompletion, intelligent refactoring, and immediate feedback in IDEs.
-   **Easier Collaboration:** Provides clear contracts for component interfaces, facilitating teamwork.
-   **Scalability:** Helps manage complexity in large codebases.

## Setting Up a React TypeScript Project:

The easiest way to start a new React project with TypeScript is using Create React App or Next.js.

### Using Create React App with TypeScript:

```bash
npx create-react-app my-react-ts-app --template typescript
cd my-react-ts-app
npm start
```

This command sets up a React project with all the necessary TypeScript configurations (`tsconfig.json`).

## Basic Type Definitions:

### 1. Typing Props:

Define an interface or type alias for your component's props. This ensures that the component receives the correct data types.

```tsx
// Welcome.tsx
import React from 'react';

interface WelcomeProps {
  name: string;
  age?: number; // Optional prop
  isLoggedIn: boolean;
}

const Welcome: React.FC<WelcomeProps> = ({ name, age, isLoggedIn }) => {
  return (
    <div>
      <h2>Hello, {name}!</h2>
      {age && <p>You are {age} years old.</p>}
      {isLoggedIn ? <p>Welcome back!</p> : <p>Please log in.</p>}
    </div>
  );
};

export default Welcome;
```

### 2. Typing State with `useState`:

When using `useState`, TypeScript often infers the type from the initial value. However, you can explicitly define the type for clarity or when the initial state is `null`.

```tsx
// Counter.tsx
import React, { useState } from 'react';

interface User {
  id: number;
  name: string;
}

const Counter: React.FC = () => {
  const [count, setCount] = useState<number>(0); // Explicitly type as number
  const [user, setUser] = useState<User | null>(null); // User can be User or null

  const increment = () => setCount(prevCount => prevCount + 1);

  useEffect(() => {
    // Simulate fetching user data
    setTimeout(() => {
      setUser({ id: 1, name: 'Alice' });
    }, 1000);
  }, []);

  return (
    <div>
      <p>Count: {count}</p>
      <button onClick={increment}>Increment</button>
      {user ? <p>User: {user.name}</p> : <p>Loading user...</p>}
    </div>
  );
};

export default Counter;
```

### 3. Typing Event Handlers:

TypeScript provides types for common React events.

```tsx
// MyForm.tsx
import React, { useState } from 'react';

const MyForm: React.FC = () => {
  const [inputValue, setInputValue] = useState<string>('');

  const handleChange = (event: React.ChangeEvent<HTMLInputElement>) => {
    setInputValue(event.target.value);
  };

  const handleSubmit = (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    console.log('Submitted:', inputValue);
  };

  return (
    <form onSubmit={handleSubmit}>
      <input type="text" value={inputValue} onChange={handleChange} />
      <button type="submit">Submit</button>
    </form>
  );
};

export default MyForm;
```

## What you will learn:

- The benefits of using TypeScript in React development.
- How to set up a React project with TypeScript.
- Defining types for component props using interfaces.
- Typing state variables with the `useState` Hook.
- Typing event handlers for various DOM events.
- Writing more robust and maintainable React code with static typing.

## Further Reading:

- [React Official Docs: TypeScript](https://react.dev/learn/typescript)
- [TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/)
- [W3Schools: React TypeScript](https://www.w3schools.com/react/react_typescript.asp)