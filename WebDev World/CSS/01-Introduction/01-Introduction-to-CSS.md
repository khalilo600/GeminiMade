# 01 - Introduction to CSS

CSS (Cascading Style Sheets) is a stylesheet language used to describe the presentation of a document written in HTML or XML (including XML dialects such as SVG, MathML, or XHTML). CSS describes how elements should be rendered on screen, on paper, in speech, or on other media.

## What is CSS?

- CSS is used to style the layout of Web pages. It can control the color, font, size, spacing, layout, and many other aspects of HTML elements.
- It separates the presentation and content, making web development more efficient and manageable.

## How CSS Works:

1.  **Browser Reads HTML:** The browser loads the HTML document.
2.  **Browser Reads CSS:** It then loads the CSS stylesheets linked to the HTML document.
3.  **Applies Styles:** The browser applies the styles to the corresponding HTML elements.
4.  **Renders Page:** The final styled page is displayed to the user.

## Types of CSS:

- **Inline CSS:** Applied directly to an HTML element using the `style` attribute. (Generally not recommended for large projects).
- **Internal/Embedded CSS:** Placed within `<style>` tags in the `<head>` section of an HTML document. (Suitable for single pages).
- **External CSS:** Written in a separate `.css` file and linked to the HTML document using the `<link>` tag. (Recommended for most projects).

## Example (External CSS):

**`index.html`:**
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My Page</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <h1>Hello World</h1>
    <p>This is a paragraph.</p>
</body>
</html>
```

**`style.css`:**
```css
h1 {
  color: blue;
}
p {
  font-size: 16px;
}
```

## What you will learn:

- The fundamental role of CSS in web development.
- Different ways to include CSS in an HTML document.
- Basic syntax of CSS rules.

## Further Reading:

- [MDN Web Docs: CSS basics](https://developer.mozilla.org/en-US/docs/Learn/CSS/First_steps/What_is_CSS)
- [W3Schools: CSS Introduction](https://www.w3schools.com/css/css_intro.asp)