# 04 - HTML Attributes

HTML attributes provide additional information about HTML elements. They are always specified in the start tag and usually come in name/value pairs like: `name="value"`.

## Common Attributes:

- `src`: Specifies the path to the image for `<img>` tags.
- `href`: Specifies the URL of the page the link goes to for `<a>` tags.
- `alt`: Specifies an alternative text for an image, if the image cannot be displayed.
- `style`: Used to add inline CSS styles to an element.
- `class`: Specifies one or more classnames for an element (often used for CSS styling and JavaScript manipulation).
- `id`: Specifies a unique ID for an element (often used for CSS styling and JavaScript manipulation).

## Example:

```html
<img src="image.jpg" alt="A descriptive image" width="500" height="600">
<a href="https://www.example.com" target="_blank">Visit Example.com</a>
<p style="color:blue;" class="highlight">This is a blue paragraph.</p>
```

## What you will learn:

- How to use attributes to provide extra information about elements.
- Understanding common global and element-specific attributes.
- Best practices for using attributes.
- **Syntax and structure of HTML attributes.**
- **Types of attributes: global, element-specific, and event attributes.**
- **Detailed examples of essential attributes (`id`, `class`, `src`, `href`, `alt`, `style`, `title`, `data-*`).**
- **Accessibility considerations when using attributes.**

## Detailed Learning Content:

### How to Use Attributes to Provide Extra Information About Elements

Attributes are modifiers for HTML elements. They provide additional information about an element that isn't part of its content. This information can be used by browsers to render the element, by CSS for styling, or by JavaScript for dynamic manipulation.

**Syntax:**
Attributes are always placed in the opening tag of an HTML element. They consist of a name and a value, separated by an equals sign (`=`), with the value enclosed in double quotes (`"`) or single quotes (`'`).

```html
<element attribute-name="attribute-value">
    Content
</element>
```

**Example:**
```html
<a href="https://www.example.com" target="_blank" title="Go to Example Website">Visit Example</a>
```
In this `<a>` element:
-   `href` is the attribute name, and `"https://www.example.com"` is its value.
-   `target` is the attribute name, and `"_blank"` is its value.
-   `title` is the attribute name, and `"Go to Example Website"` is its value.

### Understanding Common Global and Element-Specific Attributes

HTML attributes can be broadly categorized into global attributes (which can be used on almost any HTML element) and element-specific attributes (which are only relevant to certain elements).

#### Global Attributes

Global attributes are common to all HTML elements, though they might not have an effect on some elements.

-   `class`: Specifies one or more class names for an element. Used to apply CSS styles and for JavaScript to select and manipulate elements. Multiple classes are separated by spaces.
    ```html
    <p class="text-center large-font">This text is centered and large.</p>
    ```
-   `id`: Specifies a unique identifier for an element within an HTML document. `id` values must be unique. Primarily used for linking (with fragment identifiers), styling with CSS, and manipulating with JavaScript.
    ```html
    <div id="main-content">...</div>
    ```
-   `style`: Specifies inline CSS styles for an element. While useful for quick tests, it's generally recommended to use external CSS stylesheets for better separation of concerns and maintainability.
    ```html
    <p style="color: red; font-size: 16px;">This text is red and 16px.</p>
    ```
-   `title`: Provides advisory information about the element. The value is typically displayed as a tooltip when the user hovers over the element.
    ```html
    <img src="logo.png" alt="Company Logo" title="Our company logo">
    ```
-   `lang`: Specifies the primary language of the element's content. Useful for accessibility and search engines, especially when content within an element is in a different language than the overall document.
    ```html
    <p lang="es">Hola mundo!</p>
    ```
-   `data-*`: Custom data attributes. These allow you to store extra information on standard HTML elements without any other hacks like non-standard attributes or extra DOM properties. They are primarily intended to store custom data private to the page or application, for which there are no more appropriate attributes or elements.
    ```html
    <button data-product-id="123" data-product-name="Laptop">Add to Cart</button>
    ```
-   `tabindex`: Specifies the tab order of an element (when the Tab key is used for navigating). Important for keyboard accessibility.
    ```html
    <input type="text" tabindex="1">
    <button tabindex="2">Submit</button>
    ```

#### Element-Specific Attributes

These attributes are only applicable to certain HTML elements.

-   `src` (for `<img>`, `<script>`, `<video>`, `<audio>`, `<iframe>`): Specifies the source (URL) of the embedded content.
    ```html
    <img src="images/hero.jpg" alt="Hero image">
    <script src="js/main.js"></script>
    ```
-   `href` (for `<a>`, `<link>`, `<base>`): Specifies the URL of the linked resource.
    ```html
    <a href="contact.html">Contact Us</a>
    <link rel="stylesheet" href="css/style.css">
    ```
-   `alt` (for `<img>`, `<area>`, `<input type="image">`): Provides alternative text for an image, which is crucial for accessibility (screen readers) and when the image cannot be displayed.
    ```html
    <img src="missing.jpg" alt="A placeholder image for a broken link">
    ```
-   `width`, `height` (for `<img>`, `<video>`, `<canvas>`, `<iframe>`): Specifies the width and height of the element in pixels.
    ```html
    <img src="thumbnail.png" alt="Product thumbnail" width="100" height="100">
    ```
-   `target` (for `<a>`, `<form>`): Specifies where to open the linked document or the response from a form submission.
    -   `_self`: Opens the document in the same window/tab (default).
    -   `_blank`: Opens the document in a new window/tab.
    -   `_parent`: Opens the document in the parent frame.
    -   `_top`: Opens the document in the full body of the window.
    ```html
    <a href="external.html" target="_blank">Open in new tab</a>
    ```
-   `type` (for `<input>`, `<button>`, `<script>`, `<link>`, `<style>`): Specifies the type of input, button, script, or linked resource.
    ```html
    <input type="email" placeholder="Enter your email">
    <button type="submit">Send</button>
    ```
-   `value` (for `<input>`, `<button>`, `<option>`): Specifies the initial value for an input field, the text for a button, or the value to be sent to the server for an option.
    ```html
    <input type="text" value="Default Text">
    <button value="submit_form">Submit</button>
    ```
-   `disabled` (for `<input>`, `<button>`, `<select>`, `<textarea>`, `<fieldset>`): A boolean attribute that, when present, specifies that the element should be disabled.
    ```html
    <input type="text" disabled>
    ```
-   `checked` (for `<input type="checkbox">`, `<input type="radio">`): A boolean attribute that, when present, specifies that an input field should be pre-selected.
    ```html
    <input type="checkbox" checked>
    ```
-   `selected` (for `<option>`): A boolean attribute that, when present, specifies that an option should be pre-selected in a drop-down list.
    ```html
    <select>
        <option value="apple">Apple</option>
        <option value="banana" selected>Banana</option>
    </select>
    ```

#### Event Attributes

Event attributes allow you to specify JavaScript code to be executed when a particular event occurs (e.g., a user clicks a button, a page loads).

-   `onclick`: Script to be run when the element is clicked.
    ```html
    <button onclick="alert('Hello!')">Click Me</button>
    ```
-   `onload`: Script to be run when the element (or the page) has loaded.
    ```html
    <body onload="doSomethingWhenPageLoads()">...</body>
    ```
-   `onmouseover`, `onmouseout`: Scripts to be run when the mouse pointer moves over or out of an element.
    ```html
    <div onmouseover="this.style.backgroundColor='yellow'" onmouseout="this.style.backgroundColor='white'">Hover over me</div>
    ```

### Best Practices for Using Attributes

-   **Always use quotes for attribute values:** Even if some values don't strictly require them, it's good practice for consistency and to prevent issues with values containing spaces or special characters.
-   **Use semantic attributes where possible:** For example, use `alt` for images for accessibility.
-   **Prioritize external CSS over inline `style` attributes:** For better maintainability and separation of concerns.
-   **Use `id` for unique elements, `class` for reusable styles:** `id` should be unique per page, while `class` can be applied to multiple elements.
-   **Leverage `data-*` attributes for custom data:** When you need to store extra information related to an element that isn't covered by standard attributes.
-   **Consider accessibility:** Attributes like `alt`, `lang`, `title`, and `tabindex` are vital for making your web content accessible to all users.
-   **Validate your HTML:** Use an HTML validator to catch errors related to incorrect attribute usage or syntax.

## Further Reading:

- [MDN Web Docs: HTML attributes](https://developer.mozilla.org/en-US/docs/Web/HTML/Attributes)
- [W3Schools HTML Attributes](https://www.w3schools.com/html/html_attributes.asp)
- [HTML Living Standard: Attributes](https://html.spec.whatwg.org/multipage/syntax.html#attributes)
- [Web Accessibility Initiative (WAI) - ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/)