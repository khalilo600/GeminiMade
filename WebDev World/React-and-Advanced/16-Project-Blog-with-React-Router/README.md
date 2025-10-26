# 16 - Project: Blog with React Router

**Technologies:** React (Hooks), React Router, HTML, CSS

This project involves building a multi-page blog application using React and React Router. It will allow you to practice routing, component composition, and dynamic content rendering to create a more complex single-page application.

## Project Goal:

Develop a functional blog application with multiple pages (Home, About, Blog Posts, Single Post View) and navigation using React Router.

## Key Features to Implement:

*   **Home Page:** A welcoming page, possibly with a brief introduction or featured posts.
*   **About Page:** Information about the blog or author.
*   **Blog Posts Page:** Displays a list of all blog posts, each with a title, author, date, and a link to the full post.
*   **Single Post View:** A dedicated page for each blog post, showing its full content.
*   **Navigation:** Use React Router's `Link` component for seamless client-side navigation between pages.
*   **Dynamic Routing:** Implement dynamic routes for individual blog posts (e.g., `/posts/:id`).
*   **Mock Data:** Use a JavaScript array of objects to simulate blog post data.
*   **Responsive Design:** Ensure the blog is usable and looks good on various screen sizes.

## Learning Objectives:

Upon completing this project, you should be able to:

*   Set up and configure React Router for multi-page navigation.
*   Define static and dynamic routes.
*   Use `Link` and `useParams` (for dynamic routes) effectively.
*   Compose multiple React components to build complex views.
*   Manage and display data from a mock source.
*   Apply styling to create a visually appealing blog layout.

## Getting Started:

1.  **Setup React Project:** If you haven't already, create a new React project using `npx create-react-app react-blog`.
2.  **Install React Router:** `npm install react-router-dom` or `yarn add react-router-dom`.
3.  **Define Mock Data:** Create a `posts.js` file (or similar) with an array of blog post objects.
4.  **Component Structure:** Plan your components. You'll likely need:
    *   `App.js` (main router setup)
    *   `Home.js`
    *   `About.js`
    *   `PostsList.js` (displays all posts)
    *   `SinglePost.js` (displays one post)
    *   `Navbar.js` (for navigation)
5.  **Implement Routing:** Set up `BrowserRouter`, `Routes`, and `Route` in `App.js`.
6.  **Build Components:** Create each component, fetching data (from mock data) and rendering content.
7.  **Navigation:** Use `Link` components for navigation.
8.  **Dynamic Post View:** Use `useParams` in `SinglePost.js` to get the post ID from the URL and display the corresponding post.
9.  **Styling:** Apply CSS to make your blog visually appealing.

## Deliverables:

*   `src/App.js`
*   `src/index.js` (for router setup)
*   `src/components/Home.js`
*   `src/components/About.js`
*   `src/components/PostsList.js`
*   `src/components/SinglePost.js`
*   `src/components/Navbar.js`
*   `src/data/posts.js` (mock data)
*   `src/index.css` or `src/App.css`

---

This project is a great way to build a multi-page application experience using React Router. Good luck!