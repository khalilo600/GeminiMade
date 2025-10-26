# 14 - Fetching Data from APIs

Fetching data from external APIs is a very common task in modern React applications. This module will cover how to make HTTP requests to retrieve data and manage the asynchronous nature of these operations using `useEffect` and `useState` Hooks.

## Key Concepts:

-   **HTTP Requests:** Web applications communicate with servers using HTTP requests (GET, POST, PUT, DELETE, etc.) to retrieve or send data.
-   **APIs (Application Programming Interfaces):** A set of rules and protocols for building and interacting with software applications. In web development, this often refers to RESTful APIs that return data in JSON format.
-   **Asynchronous Operations:** Network requests are asynchronous, meaning they don't block the main thread of execution. JavaScript handles this using Promises and `async/await`.

## Using `fetch` with `useEffect` and `useState`:

The `fetch` API is a modern, Promise-based way to make network requests in the browser. We typically use it inside a `useEffect` Hook to perform data fetching when a component mounts or when certain dependencies change.

```jsx
import React, { useState, useEffect } from 'react';

function PostList() {
  const [posts, setPosts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    // Define an async function inside useEffect
    const fetchPosts = async () => {
      try {
        const response = await fetch('https://jsonplaceholder.typicode.com/posts');
        if (!response.ok) {
          throw new Error(`HTTP error! status: ${response.status}`);
        }
        const data = await response.json();
        setPosts(data);
      } catch (err) {
        setError(err);
      } finally {
        setLoading(false);
      }
    };

    fetchPosts();

    // Optional: Cleanup function if you need to cancel requests
    // return () => { /* cleanup logic */ };
  }, []); // Empty dependency array means this effect runs once on mount

  if (loading) {
    return <div>Loading posts...</div>;
  }

  if (error) {
    return <div>Error: {error.message}</div>;
  }

  return (
    <div>
      <h1>Posts</h1>
      <ul>
        {posts.map(post => (
          <li key={post.id}>
            <h3>{post.title}</h3>
            <p>{post.body}</p>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default PostList;
```

## Handling Loading and Error States:

It's crucial to manage the different states of a data fetching operation:

-   **Loading State:** Display a loading indicator (`loading: true`) while the data is being fetched.
-   **Success State:** Render the fetched data (`posts` array is populated).
-   **Error State:** Display an error message (`error` is not null) if the request fails.

## Aborting Fetch Requests (Cleanup):

For long-running requests or when a component might unmount before a fetch completes, it's good practice to abort the request to prevent memory leaks or setting state on an unmounted component. This can be done using `AbortController`.

```jsx
import React, { useState, useEffect } from 'react';

function UserProfile({ userId }) {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const abortController = new AbortController();
    const signal = abortController.signal;

    const fetchUser = async () => {
      setLoading(true);
      setError(null);
      try {
        const response = await fetch(`https://jsonplaceholder.typicode.com/users/${userId}`, { signal });
        if (!response.ok) {
          throw new Error(`HTTP error! status: ${response.status}`);
        }
        const data = await response.json();
        setUser(data);
      } catch (err) {
        if (err.name === 'AbortError') {
          console.log('Fetch aborted');
        } else {
          setError(err);
        }
      } finally {
        setLoading(false);
      }
    };

    fetchUser();

    // Cleanup function to abort the fetch request if component unmounts or userId changes
    return () => {
      abortController.abort();
    };
  }, [userId]); // Re-run effect when userId changes

  if (loading) return <div>Loading user profile...</div>;
  if (error) return <div>Error: {error.message}</div>;
  if (!user) return <div>No user data found.</div>;

  return (
    <div>
      <h2>{user.name}</h2>
      <p>Email: {user.email}</p>
      <p>Phone: {user.phone}</p>
    </div>
  );
}

export default UserProfile;
```

## What you will learn:

- How to make HTTP GET requests using the `fetch` API in React.
- Managing asynchronous operations with `async/await` inside `useEffect`.
- Handling loading, success, and error states during data fetching.
- Implementing cleanup logic for network requests using `AbortController`.
- Best practices for fetching data in functional React components.

## Further Reading:

- [MDN Web Docs: Using Fetch](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch)
- [React Official Docs: Fetching Data with Effects](https://react.dev/learn/synchronizing-with-effects#fetching-data)
- [CSS-Tricks: A Complete Guide to `useEffect`](https://css-tricks.com/a-complete-guide-to-useeffect/)