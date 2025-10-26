# 09 - Events

Events are actions or occurrences that happen in the system you are programming, which the system tells you about so you can respond to them in some way. In web development, events are typically user interactions (like clicks, key presses, mouse movements) or browser actions (like page loading, resizing).

## Event Handling:

JavaScript allows you to execute code when events occur. This is called event handling.

### Ways to Handle Events:

1.  **Inline Event Handlers (Discouraged):** Directly in the HTML element's attribute.

    ```html
    <button onclick="alert('Button clicked!')">Click Me</button>
    ```

2.  **Traditional DOM Event Handlers:** Assigning a function to an event property of a DOM element.

    ```javascript
    const button = document.getElementById("myButton");
    button.onclick = function() {
      alert('Button clicked!');
    };
    ```

3.  **`addEventListener()` (Recommended):** The most flexible and powerful way to handle events. It allows multiple event handlers for a single event on a single element.

    ```javascript
    const button = document.getElementById("myButton");

    button.addEventListener("click", function() {
      console.log("Button was clicked!");
    });

    // You can add another handler for the same event
    button.addEventListener("click", function() {
      button.style.backgroundColor = "lightblue";
    });
    ```

    - `removeEventListener()`: Used to remove an event handler previously added with `addEventListener()`.

## Common Events:

- **Mouse Events:**
    - `click`: When an element is clicked.
    - `dblclick`: When an element is double-clicked.
    - `mousedown`, `mouseup`: When a mouse button is pressed/released over an element.
    - `mouseover`, `mouseout`: When the mouse pointer enters/leaves an element.
    - `mousemove`: When the mouse pointer is moved over an element.

- **Keyboard Events:**
    - `keydown`: When a key is pressed down.
    - `keyup`: When a key is released.
    - `keypress`: When a key is pressed and released (fires continuously if held down).

- **Form Events:**
    - `submit`: When a form is submitted.
    - `change`: When the value of an input element changes (e.g., dropdown, checkbox).
    - `focus`, `blur`: When an element gains/loses focus.
    - `input`: When the value of an `<input>` or `<textarea>` element is changed.

- **Document/Window Events:**
    - `load`: When the entire page has loaded, including all dependent resources.
    - `DOMContentLoaded`: When the HTML document has been completely loaded and parsed, without waiting for stylesheets, images, and subframes to finish loading.
    - `resize`: When the browser window is resized.
    - `scroll`: When the user scrolls the document.

## The Event Object:

When an event occurs, an `Event` object is automatically passed to the event handler function. This object contains useful information about the event.

```javascript
document.addEventListener("click", function(event) {
  console.log("Event type: " + event.type);
  console.log("Target element: " + event.target.tagName);
  console.log("Mouse X position: " + event.clientX);
});
```

## Event Propagation (Bubbling and Capturing):

When an event occurs on an element, it can propagate through the DOM tree. This process has two phases:

- **Capturing Phase:** The event travels from the `window` down to the target element.
- **Bubbling Phase:** The event travels from the target element up to the `window`.

- `event.stopPropagation()`: Prevents further propagation of the current event in the capturing and bubbling phases.
- `event.preventDefault()`: Stops the default action of an element (e.g., preventing a link from navigating, or a form from submitting).

## What you will learn:

- Understanding what events are and how they are handled in JavaScript.
- Different methods for attaching event listeners to elements.
- Common types of events (mouse, keyboard, form, document/window).
- How to use the `Event` object to get information about an event.
- Concepts of event propagation (bubbling and capturing) and how to control it.

## Further Reading:

- [MDN Web Docs: Introduction to events](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Building_blocks/Events)
- [W3Schools: JavaScript HTML DOM Events](https://www.w3schools.com/js/js_htmldom_events.asp)