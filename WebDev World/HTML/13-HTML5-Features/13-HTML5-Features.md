# 13 - HTML5 Features

HTML5 introduced a wealth of new features, elements, and APIs that significantly enhanced web development capabilities, making it easier to create rich, interactive, and semantic web applications.

## Key HTML5 Features:

- **New Semantic Elements:** As discussed in the previous module, HTML5 introduced elements like `<header>`, `<nav>`, `<main>`, `<article>`, `<section>`, `<aside>`, and `<footer>` for better document structure and meaning.

- **Multimedia Elements:** Native support for audio and video embedding with `<audio>` and `<video>` tags, eliminating the need for third-party plugins like Flash.

- **Canvas and SVG:**
    - `<canvas>`: Provides an API for drawing graphics via JavaScript, useful for animations, games, and data visualizations.
    - SVG (Scalable Vector Graphics): An XML-based vector image format for two-dimensional graphics with support for interactivity and animation.

- **Form Enhancements:** New input types (e.g., `date`, `email`, `number`, `range`, `tel`, `url`, `search`), new attributes (e.g., `placeholder`, `required`, `autofocus`), and new elements (e.g., `<datalist>`, `<output>`) for better form validation and user experience.

- **Geolocation API:** Allows web applications to access the user's geographical location (with user permission).

- **Local Storage and Session Storage:** Provides ways for web applications to store data locally within the user's browser, offering more persistent storage than cookies.

- **Web Workers:** Allows scripts to run in the background, separate from the main execution thread, improving application responsiveness.

- **WebSockets:** Provides a full-duplex communication channel over a single TCP connection, enabling real-time interactive communication between the client and server.

## Example (Canvas):

```html
<canvas id="myCanvas" width="200" height="100" style="border:1px solid #000000;"></canvas>

<script>
  var c = document.getElementById("myCanvas");
  var ctx = c.getContext("2d");
  ctx.moveTo(0,0);
  ctx.lineTo(200,100);
  ctx.stroke();
</script>
```

## What you will learn:

- An overview of the significant new features introduced in HTML5.
- Understanding the purpose and basic usage of key HTML5 APIs and elements.
- How HTML5 has modernized web development.

## Further Reading:

- [MDN Web Docs: HTML5](https://developer.mozilla.org/en-US/docs/Web/Guide/HTML/HTML5)
- [W3Schools: HTML5 Tutorial](https://www.w3schools.com/html/html5_intro.asp)