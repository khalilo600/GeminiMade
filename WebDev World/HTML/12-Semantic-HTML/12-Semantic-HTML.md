# 12 - Semantic HTML

Semantic HTML introduces meaning to the web page beyond just presentation. It uses HTML tags that clearly describe their purpose to both the browser and the developer, improving accessibility, SEO, and code readability.

## Why Semantic HTML?

- **Accessibility:** Screen readers can better interpret the page structure for visually impaired users.
- **SEO (Search Engine Optimization):** Search engines can better understand the content and context of your web pages, leading to improved rankings.
- **Readability:** Makes the code easier for developers to understand and maintain.

## Common Semantic Elements:

- `<header>`: Represents introductory content, typically containing a group of introductory or navigational aids.
- `<nav>`: Represents a section of a page that links to other pages or to parts within the page: a section with navigation links.
- `<main>`: Represents the dominant content of the `<body>` of a document. It should only appear once per document.
- `<article>`: Represents a self-contained composition in a document, page, application, or site, which is intended to be independently distributable or reusable.
- `<section>`: Represents a standalone section of functionality contained within an HTML document, typically with a heading.
- `<aside>`: Represents a portion of a document whose content is only indirectly related to the document's main content (e.g., sidebars, pull quotes).
- `<footer>`: Represents a footer for its nearest sectioning content or sectioning root element. Typically contains authorship information, copyright data, or related documents.

## Example:

```html
<header>
  <h1>Website Title</h1>
  <nav>
    <ul>
      <li><a href="/">Home</a></li>
      <li><a href="/about">About</a></li>
    </ul>
  </nav>
</header>

<main>
  <article>
    <h2>Article Title</h2>
    <p>Article content...</p>
  </article>
  <aside>
    <h3>Related Links</h3>
    <ul>
      <li>Link 1</li>
      <li>Link 2</li>
    </ul>
  </aside>
</main>

<footer>
  <p>&copy; 2023 My Website</p>
</footer>
```

## What you will learn:

- The importance of using semantic HTML for better web development practices.
- How to use semantic elements to structure your web pages meaningfully.
- Improving accessibility and SEO through semantic markup.

## Further Reading:

- [MDN Web Docs: Semantic HTML](https://developer.mozilla.org/en-US/docs/Glossary/Semantic_HTML)
- [W3Schools: HTML Semantic Elements](https://www.w3schools.com/html/html5_semantic_elements.asp)