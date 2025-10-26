const posts = [
    {
      id: 1,
      title: "Getting Started with React",
      author: "Jane Doe",
      date: "2023-01-15",
      excerpt: "A beginner's guide to understanding the core concepts of React and setting up your first project.",
      content: "<p>React is a powerful JavaScript library for building user interfaces. This post will walk you through the initial setup, JSX, and component basics. We'll cover how to create your first functional component, understand props, and render it to the DOM. Dive into the world of declarative UI development and see how React simplifies complex web applications.</p><p>Key topics include: Virtual DOM, component lifecycle (conceptual), and the benefits of a component-based architecture. By the end of this guide, you'll have a solid foundation to start building your own React applications.</p>"
    },
    {
      id: 2,
      title: "Mastering CSS Flexbox for Layouts",
      author: "John Smith",
      date: "2023-02-01",
      excerpt: "Unlock the power of Flexbox to create flexible and responsive layouts with ease.",
      content: "<p>CSS Flexbox is a one-dimensional layout method that helps you design flexible and efficient layouts. This article explores its core concepts: flex containers and flex items. We'll delve into properties like <code>flex-direction</code>, <code>justify-content</code>, <code>align-items</code>, and <code>flex-wrap</code> to show you how to arrange elements in rows or columns.</p><p>Learn how to create responsive designs that adapt to any screen size without complex floats or positioning. Practical examples will demonstrate how to build common UI patterns like navigation bars, card layouts, and evenly spaced elements. Master Flexbox and take your CSS layout skills to the next level!</p>"
    },
    {
      id: 3,
      title: "JavaScript Async/Await Explained",
      author: "Alice Johnson",
      date: "2023-02-20",
      excerpt: "Demystifying asynchronous JavaScript with modern async/await syntax.",
      content: "<p>Asynchronous JavaScript can be tricky, but <code>async/await</code> makes it much more manageable. This post breaks down how these keywords simplify working with Promises and improve code readability. We'll start with a quick recap of Promises and then dive into how <code>async</code> functions always return a Promise and how <code>await</code> pauses execution until a Promise settles.</p><p>Discover how to write cleaner, more synchronous-looking asynchronous code, handle errors with <code>try...catch</code>, and manage loading states effectively. Practical examples will illustrate data fetching from APIs and other common asynchronous patterns. Say goodbye to callback hell and embrace the elegance of <code>async/await</code>!</p>"
    },
    {
      id: 4,
      title: "Introduction to HTML5 Semantic Elements",
      author: "Bob Williams",
      date: "2023-03-10",
      excerpt: "Enhance your web pages with meaningful structure using HTML5 semantic tags.",
      content: "<p>HTML5 introduced a suite of semantic elements that bring more meaning and structure to your web pages. This article explores tags like <code>&lt;header&gt;</code>, <code>&lt;nav&gt;</code>, <code>&lt;main&gt;</code>, <code>&lt;article&gt;</code>, <code>&lt;section&gt;</code>, and <code>&lt;footer&gt;</code>. Understanding their purpose is crucial for improving accessibility, SEO, and overall code readability.</p><p>Learn how to use these tags to describe the content they contain, rather than just how they look. We'll provide examples of how to structure a typical web page using semantic HTML, making your markup more robust and understandable for both browsers and developers. Build better, more meaningful web experiences with semantic HTML5!</p>"
    }
  ];
  
  export default posts;
