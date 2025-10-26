# 11 - Pseudo-classes and Pseudo-elements

CSS pseudo-classes and pseudo-elements are powerful tools that allow you to apply styles to elements based on their state, position, or to specific parts of an element without adding extra HTML classes or IDs.

## Pseudo-classes (`:`) :

Pseudo-classes are used to define a special state of an element. They select elements that are in a specific state, such as when they are hovered over, focused, or are the first child of their parent.

### Common Pseudo-classes:

- **`:hover`:** Selects an element when the user mouses over it.

  ```css
  a:hover {
    color: hotpink;
  }
  ```

- **`:active`:** Selects the active link.
- **`:focus`:** Selects an element that has received focus (e.g., an input field).

  ```css
  input:focus {
    border: 2px solid blue;
  }
  ```

- **`:visited`:** Selects links that have been visited by the user.
- **`:link`:** Selects unvisited links.

- **`:first-child`:** Selects the first child of its parent.
- **`:last-child`:** Selects the last child of its parent.
- **`:nth-child(n)`:** Selects elements based on their position among a group of siblings.

  ```css
  li:nth-child(odd) {
    background-color: #f2f2f2;
  }
  ```

- **`:not(selector)`:** Selects every element that is NOT the specified element/selector.

  ```css
  p:not(.intro) {
    font-weight: bold;
  }
  ```

## Pseudo-elements (`::`) :

Pseudo-elements are used to style specified parts of an element. They create a virtual element that is not explicitly defined in the HTML.

### Common Pseudo-elements:

- **`::before`:** Inserts content before the content of an element.
- **`::after`:** Inserts content after the content of an element.

  ```css
  h1::before {
    content: "\201C"; /* Unicode for left double quotation mark */
    color: gray;
    font-size: 2em;
  }
  ```

- **`::first-letter`:** Selects the first letter of the first line of a block-level element.
- **`::first-line`:** Selects the first line of a block-level element.

  ```css
  p::first-letter {
    font-size: 200%;
    color: #8A2BE2;
  }
  ```

- **`::selection`:** Selects the portion of an element that is highlighted by the user.

  ```css
  ::selection {
    background-color: yellow;
    color: black;
  }
  ```

## What you will learn:

- The difference between pseudo-classes and pseudo-elements.
- How to use pseudo-classes to style elements based on their state or position.
- How to use pseudo-elements to style specific parts of an element or insert generated content.
- Enhancing user interaction and visual design without altering HTML structure.

## Further Reading:

- [MDN Web Docs: Pseudo-classes](https://developer.mozilla.org/en-US/docs/Web/CSS/Pseudo-classes)
- [MDN Web Docs: Pseudo-elements](https://developer.mozilla.org/en-US/docs/Web/CSS/Pseudo-elements)
- [W3Schools: CSS Pseudo-classes](https://www.w3schools.com/css/css_pseudo_classes.asp)
- [W3Schools: CSS Pseudo-elements](https://www.w3schools.com/css/css_pseudo_elements.asp)