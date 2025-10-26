# 10 - React Router

React Router is a standard library for routing in React. It enables you to build single-page applications with multiple views or pages, allowing users to navigate between different components without full page reloads. This provides a more fluid and app-like user experience.

## What is Routing?

In traditional multi-page applications, when you click a link, the browser requests a new HTML page from the server. In a Single-Page Application (SPA), the browser loads a single HTML page, and JavaScript dynamically updates the content as the user navigates. Routing is the mechanism that maps URLs to specific components or views within your SPA.

## Key Concepts of React Router:

1.  **`BrowserRouter`:**
    - A router that uses the HTML5 history API (`pushState`, `replaceState`, `popstate` events) to keep your UI in sync with the URL. It's the recommended router for web projects.
    - You wrap your entire application (or the part that needs routing) with `<BrowserRouter>`.

2.  **`Routes` and `Route`:**
    - `<Routes>`: A component that renders the first `<Route>` that matches the current URL.
    - `<Route>`: Defines a mapping between a URL path and a component to render when that path is matched.

3.  **`Link`:**
    - A component that creates a navigation link. It renders an accessible anchor tag (`<a>`) with a real `href` that points to the resource.
    - Using `<Link>` prevents full page reloads, making navigation faster.

4.  **`Outlet`:**
    - Used in parent route elements to render their child route elements. This allows for nested routing and shared layouts.

## Installation:

First, install React Router:

```bash
npm install react-router-dom
# or
yarn add react-router-dom
```

## Basic Usage Example:

**`App.js`:**
```jsx
import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';

// Define some simple components for our pages
function Home() {
  return <h2>Home</h2>;
}

function About() {
  return <h2>About</h2>;
}

function Contact() {
  return <h2>Contact</h2>;
}

function App() {
  return (
    <Router>
      <div>
        <nav>
          <ul>
            <li>
              <Link to="/">Home</Link>
            </li>
            <li>
              <Link to="/about">About</Link>
            </li>
            <li>
              <Link to="/contact">Contact</Link>
            </li>
          </ul>
        </nav>

        {/* A <Routes> looks through its children <Route>s and renders the first one that matches the current URL. */}
        <Routes>
          <Route path="/about" element={<About />} />
          <Route path="/contact" element={<Contact />} />
          <Route path="/" element={<Home />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
```

## Nested Routes and `Outlet`:

React Router allows for nested routes, where a parent route can render a child route's component within its own layout.

```jsx
// Dashboard.js
import { Link, Outlet } from 'react-router-dom';

function Dashboard() {
  return (
    <div>
      <h2>Dashboard</h2>
      <nav>
        <Link to="profile">Profile</Link> |
        <Link to="settings">Settings</Link>
      </nav>
      <hr />
      {/* Renders the child route's component here */}
      <Outlet />
    </div>
  );
}

function Profile() {
  return <h3>Profile Page</h3>;
}

function Settings() {
  return <h3>Settings Page</h3>;
}

// In App.js, define nested routes:
// <Route path="/dashboard" element={<Dashboard />}>
//   <Route path="profile" element={<Profile />} />
//   <Route path="settings" element={<Settings />} />
// </Route>
```

## What you will learn:

- The concept of client-side routing in Single-Page Applications.
- How to set up React Router in your application using `BrowserRouter`.
- Defining routes with `Routes` and `Route` components.
- Creating navigation links with the `Link` component.
- Implementing nested routes and shared layouts using `Outlet`.

## Further Reading:

- [React Router Official Documentation](https://reactrouter.com/en/main)
- [W3Schools: React Router](https://www.w3schools.com/react/react_router.asp)