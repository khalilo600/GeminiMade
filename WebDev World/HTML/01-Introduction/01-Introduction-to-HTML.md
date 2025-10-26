# 01 - Introduction to HTML

HTML (HyperText Markup Language) is the standard markup language for documents designed to be displayed in a web browser. It can be assisted by technologies such as Cascading Style Sheets (CSS) and scripting languages such as JavaScript.

Web browsers receive HTML documents from a web server or from local storage and render the documents into multimedia web pages. HTML describes the structure of a web page semantically and originally included cues for the appearance of the document.

## What you will learn:

- What is HTML?
- The history of HTML.
- Basic document structure.
- How HTML works with CSS and JavaScript.
- **Key Concepts:**
    - **Elements and Tags:** The building blocks of HTML.
    - **Attributes:** Provide additional information about elements.
    - **Document Object Model (DOM):** The tree-like representation of an HTML document.
    - **Semantic HTML:** Using HTML elements according to their meaning.

## Detailed Learning Content:

### What is HTML?

HTML stands for HyperText Markup Language. It is the language used to create web pages. It provides the structure of a web page using a system of "markup" tags. These tags define different parts of a page, such as headings, paragraphs, images, and links. Think of HTML as the skeleton of a webpage. Without it, there would be no content to style or make interactive.

### The History of HTML

HTML was created by Tim Berners-Lee in 1991. Since then, it has evolved through several versions, with HTML5 being the latest and most widely used version. HTML5 introduced new elements and APIs that allow for more dynamic and interactive web content, such as `<video>`, `<audio>`, and `<canvas>`. Understanding its evolution helps in appreciating the current capabilities and best practices.

### Basic Document Structure

Every HTML document follows a basic structure. Here's a minimal example:

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document Title</title>
</head>
<body>
    <h1>Hello, World!</h1>
    <p>This is a paragraph.</p>
</body>
</html>
```

-   `<!DOCTYPE html>`: Declares the document type and version of HTML.
-   `<html lang="en">`: The root element of an HTML page. The `lang` attribute specifies the language of the document.
-   `<head>`: Contains meta-information about the HTML document, such as character set, viewport settings, and the page title. This content is not displayed on the web page itself.
-   `<meta charset="UTF-8">`: Specifies the character encoding for the document, ensuring proper display of various characters.
-   `<meta name="viewport" content="width=device-width, initial-scale=1.0">`: Configures the viewport for responsive design, making the page render well on different devices.
-   `<title>`: Sets the title of the web page, which appears in the browser tab or window title bar.
-   `<body>`: Contains all the visible content of the web page, such as headings, paragraphs, images, links, etc.

### How HTML works with CSS and JavaScript

HTML, CSS, and JavaScript are the three core technologies for web development, working together to create rich and interactive web experiences:

-   **HTML (Structure):** Provides the content and structure of the web page. It defines *what* is on the page.
-   **CSS (Presentation):** Controls the look and feel of the web page. It dictates *how* the HTML elements are displayed (colors, fonts, layout, etc.).
-   **JavaScript (Behavior):** Adds interactivity and dynamic behavior to the web page. It defines *how* the page responds to user actions.

**Example:**

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HTML, CSS, JS Example</title>
    <style>
        /* CSS for styling */
        body {
            font-family: Arial, sans-serif;
            background-color: #f4f4f4;
            color: #333;
        }
        .my-button {
            background-color: #007bff;
            color: white;
            padding: 10px 15px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
        }
        .my-button:hover {
            background-color: #0056b3;
        }
    </style>
</head>
<body>
    <h1>Welcome!</h1>
    <p id="message">Click the button below.</p>
    <button class="my-button" onclick="changeText()">Click Me</button>

    <script>
        // JavaScript for interactivity
        function changeText() {
            document.getElementById('message').innerText = 'Button clicked!';
        }
    </script>
</body>
</html>
```

In this example:
-   HTML provides the `<h1>`, `<p>`, and `<button>` elements.
-   CSS styles the `body` and `.my-button` to make them visually appealing.
-   JavaScript, through the `changeText()` function, modifies the text of the paragraph when the button is clicked.

### Key Concepts:

#### Elements and Tags

HTML documents are made up of HTML elements. An HTML element is defined by a start tag, some content, and an end tag.
-   **Start Tag (Opening Tag):** `<p>`
-   **Content:** This is a paragraph.
-   **End Tag (Closing Tag):** `</p>`
-   **Element:** `<p>This is a paragraph.</p>`

Some elements are "empty" and do not have an end tag, like `<img />` or `<br />`.

#### Attributes

Attributes provide additional information about HTML elements. They are always specified in the start tag and usually come in name/value pairs like: `name="value"`.

**Example:**
-   `<a href="https://www.example.com">Link</a>`: The `href` attribute specifies the URL of the page the link goes to.
-   `<img src="image.jpg" alt="Description of image">`: `src` specifies the image source, and `alt` provides alternative text for accessibility.

#### Document Object Model (DOM)

When a web page is loaded, the browser creates a Document Object Model (DOM) of the page. The DOM is a programming interface for web documents. It represents the page structure as a tree of objects, where each node in the tree is an object representing a part of the document (e.g., an element, an attribute, or a text node). JavaScript can interact with the DOM to dynamically change the content, structure, and style of a web page.

#### Semantic HTML

Semantic HTML is the use of HTML markup to reinforce the meaning of the information in web pages rather than just its presentation. For example, using `<header>`, `<nav>`, `<main>`, `<article>`, `<section>`, `<footer>` instead of just generic `<div>` elements. Semantic HTML improves accessibility, SEO, and makes the code easier to understand and maintain.

**Example of Semantic vs. Non-Semantic:**

**Non-Semantic (using `div` for everything):**
```html
<div id="header">...</div>
<div id="navigation">...</div>
<div id="content">
    <div class="article">...</div>
</div>
<div id="footer">...</div>
```

**Semantic HTML:**
```html
<header>...</header>
<nav>...</nav>
<main>
    <article>...</article>
</main>
<footer>...</footer>
```

## Further Reading:

- [MDN Web Docs: HTML](https://developer.mozilla.org/en-US/docs/Web/HTML)
- [W3C HTML Standard](https://www.w3.org/TR/html5/)
- [HTML Living Standard](https://html.spec.whatwg.org/multipage/)
- [W3Schools HTML Tutorial](https://www.w3schools.com/html/)