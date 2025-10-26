# 01 - Introduction to JavaScript

JavaScript is a lightweight, interpreted, or just-in-time compiled programming language with first-class functions. While it is most well-known as the scripting language for Web pages, many non-browser environments also use it, such as Node.js, Apache CouchDB and Adobe Acrobat. JavaScript is a multi-paradigm language, supporting event-driven, functional, and imperative programming styles.

## What is JavaScript?

- **The Language of the Web:** Along with HTML and CSS, JavaScript is one of the three core technologies of the World Wide Web. HTML structures content, CSS styles it, and JavaScript makes it interactive.
- **Client-Side Scripting:** Traditionally, JavaScript runs in the user's web browser (client-side), enabling dynamic and interactive web pages.
- **Server-Side Scripting:** With Node.js, JavaScript can also run on the server (server-side), allowing for full-stack JavaScript development.

## What JavaScript Can Do:

- **Dynamic Content:** Update HTML and CSS, react to user actions, and manipulate the DOM (Document Object Model).
- **Data Validation:** Validate user input before sending it to the server.
- **Animations and Effects:** Create interactive maps, animated graphics, and other visual effects.
- **Load Data:** Fetch data from remote servers (APIs) without reloading the page.
- **Games:** Develop browser-based games.

## How to Include JavaScript:

1.  **Inline JavaScript:** Directly within HTML tags (generally discouraged for maintainability).

    ```html
    <button onclick="alert('Hello!')">Click Me</button>
    ```

2.  **Internal JavaScript:** Within `<script>` tags in the HTML document.

    ```html
    <!DOCTYPE html>
    <html>
    <head>
        <title>My Page</title>
    </head>
    <body>
        <script>
            console.log("Hello from internal script!");
        </script>
    </body>
    </html>
    ```

3.  **External JavaScript:** In a separate `.js` file, linked using the `<script src="..."></script>` tag. This is the recommended approach.

    **`index.html`:**
    ```html
    <!DOCTYPE html>
    <html>
    <head>
        <title>My Page</title>
    </head>
    <body>
        <script src="script.js"></script>
    </body>
    </html>
    ```

    **`script.js`:**
    ```javascript
    console.log("Hello from external script!");
    ```

    **Placement of `<script>` tag:** It's generally best practice to place `<script>` tags just before the closing `</body>` tag. This ensures that the HTML content is loaded and rendered before the JavaScript tries to interact with it.

## What you will learn:

- The role of JavaScript in web development.
- Different ways to include JavaScript in an HTML document.
- Basic capabilities and applications of JavaScript.

## Further Reading:

- [MDN Web Docs: JavaScript basics](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/First_steps/What_is_JavaScript)
- [W3Schools: JavaScript Introduction](https://www.w3schools.com/js/js_intro.asp)