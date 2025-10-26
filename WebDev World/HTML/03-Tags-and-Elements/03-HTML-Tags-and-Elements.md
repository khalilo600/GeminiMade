# 03 - HTML Tags and Elements

HTML is composed of a series of **elements**, which you use to enclose or wrap different parts of content to make it appear a certain way, or act a certain way. Individual elements are identified by **tags**.

## Tags vs. Elements:

- **Tags:** These are the keywords enclosed in angle brackets, e.g., `<p>`, `<div>`, `<img>`. Tags come in pairs (opening and closing), like `<p>` and `</p>`, but some are self-closing, like `<img>`.
- **Elements:** An element consists of the opening tag, the content, and the closing tag. For example, `<p>This is a paragraph.</p>` is a paragraph element.

## Common HTML Elements:

- Headings: `<h1>`, `<h2>`, ..., `<h6>`
- Paragraphs: `<p>`
- Links: `<a>`
- Images: `<img>`
- Lists: `<ul>`, `<ol>`, `<li>`
- Divisions: `<div>`, `<span>`

## What you will learn:

- Differentiating between HTML tags and elements.
- Understanding the purpose of common HTML elements.
- How to properly nest HTML elements.
- **Structure of HTML elements: opening tags, content, closing tags, and self-closing tags.**
- **Block-level vs. Inline elements: understanding their display behavior.**
- **Semantic HTML elements: enhancing meaning and accessibility.**
- **Practical examples of various HTML elements.**

## Detailed Learning Content:

### Differentiating Between HTML Tags and Elements

While often used interchangeably, "tags" and "elements" have distinct meanings in HTML:

-   **HTML Tags:** Tags are the markers that indicate the beginning and end of an HTML element. They are enclosed in angle brackets (`< >`). For example, `<p>` is an opening tag, and `</p>` is a closing tag. Tags themselves do not convey meaning; they are just syntax.

-   **HTML Elements:** An HTML element is a complete structural unit in an HTML document. It consists of:
    1.  An **opening tag** (e.g., `<p>`).
    2.  The **content** that goes between the opening and closing tags (e.g., `This is a paragraph.`).
    3.  A **closing tag** (e.g., `</p>`).

    **Example:** The entire `<p>This is a paragraph.</p>` is an HTML element.

    Some elements are **self-closing** (or void elements) and do not have a closing tag or content. Examples include `<img>`, `<br>`, `<hr>`, `<input>`, `<meta>`, and `<link>`. They are typically written as `<img src="image.jpg" alt="Description">` or `<br />` (the trailing slash is optional in HTML5 but common in XHTML).

### Understanding the Purpose of Common HTML Elements

HTML provides a rich set of elements, each designed for a specific purpose. They can generally be categorized into block-level and inline elements based on how they are displayed by default.

#### Block-Level Elements

Block-level elements always start on a new line and take up the full width available, effectively creating a "block" on the page. They can contain other block-level elements and inline elements.

**Examples:**
-   `<h1>` to `<h6>`: Headings of different levels. `<h1>` is the most important, `<h6>` the least.
    ```html
    <h1>Main Title</h1>
    <h2>Subtitle</h2>
    ```
-   `<p>`: Paragraphs of text.
    ```html
    <p>This is a block of text.</p>
    ```
-   `<div>`: A generic container for flow content. It has no semantic meaning on its own and is often used for styling or scripting purposes.
    ```html
    <div>
        <h3>Section Title</h3>
        <p>Some content inside a div.</p>
    </div>
    ```
-   `<ul>`, `<ol>`, `<li>`: Unordered lists, ordered lists, and list items.
    ```html
    <ul>
        <li>Item 1</li>
        <li>Item 2</li>
    </ul>
    ```
-   `<header>`, `<nav>`, `<main>`, `<article>`, `<section>`, `<footer>`: Semantic block-level elements (discussed below).

#### Inline Elements

Inline elements do not start on a new line and only take up as much width as necessary. They typically contain data and other inline elements.

**Examples:**
-   `<a>`: Anchor tag, used for hyperlinks.
    ```html
    <a href="https://example.com">Visit Example</a>
    ```
-   `<strong>`, `<em>`: Used for strong importance (bold) and emphasis (italic) respectively.
    ```html
    <p>This is <strong>important</strong> text.</p>
    ```
-   `<img>`: Embeds an image into the document.
    ```html
    <img src="logo.png" alt="Company Logo">
    ```
-   `<span>`: A generic inline container for phrasing content. Like `<div>`, it has no semantic meaning and is used for styling or scripting specific parts of text.
    ```html
    <p>This is <span style="color: blue;">blue</span> text.</p>
    ```
-   `<br>`: Line break.
    ```html
    <p>First line.<br>Second line.</p>
    ```

### How to Properly Nest HTML Elements

Nesting refers to placing one HTML element inside another. Proper nesting is crucial for creating valid and well-structured HTML. The general rule is that elements must be closed in the reverse order they were opened.

**Correct Nesting:**
```html
<p>
    This is a paragraph with <strong>bold text</strong> inside.
</p>
```

**Incorrect Nesting:**
```html
<p>
    This is a paragraph with <strong>bold text.</p></strong> <!-- 'strong' closed after 'p' -->
```

Browsers often try to correct improperly nested HTML, but relying on this can lead to unpredictable rendering and accessibility issues. Always ensure your elements are properly nested.

### Semantic HTML Elements: Enhancing Meaning and Accessibility

Semantic HTML involves using HTML elements that clearly describe their meaning to both the browser and the developer. This is in contrast to non-semantic elements like `<div>` and `<span>`, which tell nothing about their content.

**Benefits of Semantic HTML:**
-   **Accessibility:** Screen readers can better interpret the page structure for visually impaired users.
-   **SEO (Search Engine Optimization):** Search engines can better understand the content and hierarchy of your page, potentially leading to better rankings.
-   **Maintainability:** Code becomes easier to read, understand, and maintain for developers.

**Common Semantic Elements:**
-   `<header>`: Represents introductory content, usually containing navigation, logos, and headings.
-   `<nav>`: Contains navigation links.
-   `<main>`: Represents the dominant content of the `<body>`.
-   `<article>`: Represents a self-contained composition in a document, page, application, or site, intended to be independently distributable or reusable (e.g., a blog post, a news story).
-   `<section>`: Represents a standalone section of content, typically with a heading.
-   `<aside>`: Represents content that is tangentially related to the content around it (e.g., sidebars, pull quotes).
-   `<footer>`: Represents a footer for its nearest sectioning content or for the root element (`<html>`).
-   `<figure>`, `<figcaption>`: Used for self-contained content like images, diagrams, code snippets, with an optional caption.

**Example of Semantic Structure:**

```html
<header>
    <img src="logo.png" alt="Website Logo">
    <nav>
        <ul>
            <li><a href="/">Home</a></li>
            <li><a href="/about">About</a></li>
        </ul>
    </nav>
</header>

<main>
    <article>
        <h1>My Blog Post Title</h1>
        <p>This is the content of my blog post.</p>
        <section>
            <h2>Comments</h2>
            <p>User comments here.</p>
        </section>
    </article>

    <aside>
        <h3>Related Articles</h3>
        <ul>
            <li><a href="#">Article 1</a></li>
            <li><a href="#">Article 2</a></li>
        </ul>
    </aside>
</main>

<footer>
    <p>&copy; 2023 My Website</p>
</footer>
```

## Further Reading:

- [MDN Web Docs: HTML elements reference](https://developer.mozilla.org/en-US/docs/Web/HTML/Element)
- [W3Schools HTML Elements](https://www.w3schools.com/html/html_elements.asp)
- [HTML Living Standard: Elements](https://html.spec.whatwg.org/multipage/semantics.html)
- [A Complete Guide to HTML Elements](https://www.freecodecamp.org/news/html-elements-a-complete-guide/)