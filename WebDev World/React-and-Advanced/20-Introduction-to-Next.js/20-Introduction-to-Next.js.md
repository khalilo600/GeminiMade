# 20 - Introduction to Next.js

Next.js is a popular open-source React framework that enables you to build fast, scalable, and SEO-friendly web applications. It extends React's capabilities by providing features like server-side rendering (SSR), static site generation (SSG), API routes, and file-system based routing, making it a powerful tool for full-stack React development.

## Why Use Next.js?

-   **Server-Side Rendering (SSR):** Renders React components on the server, sending fully formed HTML to the client. This improves initial page load performance and SEO.
-   **Static Site Generation (SSG):** Generates HTML at build time, which can be served from a CDN. Ideal for content-heavy sites that don't change frequently.
-   **File-system Based Routing:** Pages are created by adding files to the `pages` directory. No need for a separate routing library like React Router.
-   **API Routes:** Allows you to build your backend API endpoints directly within your Next.js project, creating full-stack applications.
-   **Image Optimization:** Built-in component (`next/image`) for automatic image optimization.
-   **Fast Refresh:** Provides instant feedback on edits.
-   **TypeScript Support:** Excellent out-of-the-box support for TypeScript.

## Key Concepts:

1.  **Pages:** A React Component exported from a `.js`, `.jsx`, `.ts`, or `.tsx` file in the `pages` directory. Each page is associated with a route based on its file name.

    -   `pages/index.js` -> `/`
    -   `pages/about.js` -> `/about`
    -   `pages/posts/first-post.js` -> `/posts/first-post`
    -   `pages/posts/[id].js` -> `/posts/1`, `/posts/2` (Dynamic Routes)

2.  **Data Fetching:** Next.js offers several ways to fetch data:
    -   **`getServerSideProps` (SSR):** Fetches data on each request, on the server side. The data is then passed as props to the page component.
    -   **`getStaticProps` (SSG):** Fetches data at build time. The page is pre-rendered with this data and can be served quickly from a CDN.
    -   **`getStaticPaths` (SSG with Dynamic Routes):** Used with `getStaticProps` for dynamic routes to specify which paths should be pre-rendered.
    -   **Client-side Fetching:** You can still fetch data on the client side using `useEffect` and `useState` (like in a regular React app) for data that doesn't need to be pre-rendered.

3.  **`next/link`:** A component for client-side navigation between pages. Similar to React Router's `Link`, it prevents full page reloads.

4.  **`next/image`:** An optimized `<img>` component that automatically handles image optimization (resizing, format, lazy loading).

## Setting Up a Next.js Project:

```bash
npx create-next-app@latest my-next-app
cd my-next-app
npm run dev
```

## Example: Basic Page with Data Fetching (SSG)

**`pages/posts.js`:**
```jsx
import Link from 'next/link';

function Posts({ posts }) {
  return (
    <div>
      <h1>Posts</h1>
      <ul>
        {posts.map((post) => (
          <li key={post.id}>
            <Link href={`/posts/${post.id}`}>
              {post.title}
            </Link>
          </li>
        ))}
      </ul>
    </div>
  );
}

// This function gets called at build time.
export async function getStaticProps() {
  // Call an external API endpoint to get posts.
  const res = await fetch('https://jsonplaceholder.typicode.com/posts');
  const posts = await res.json();

  // By returning { props: { posts } }, the Posts component
  // will receive `posts` as a prop at build time
  return {
    props: {
      posts,
    },
  };
}

export default Posts;
```

## What you will learn:

- The advantages of using Next.js for building React applications.
- Key features like SSR, SSG, API Routes, and file-system routing.
- How to create pages and navigate between them.
- Different strategies for data fetching (`getServerSideProps`, `getStaticProps`).
- An introduction to `next/link` and `next/image` components.

## Further Reading:

- [Next.js Official Documentation](https://nextjs.org/docs)
- [W3Schools: Next.js Tutorial](https://www.w3schools.com/nextjs/index.php)