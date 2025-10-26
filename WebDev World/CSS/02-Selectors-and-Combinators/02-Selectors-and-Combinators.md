# 02 - Selectors and Combinators

CSS selectors are used to "find" (or select) the HTML elements you want to style. Once an element is selected, you can apply CSS properties to it. Combinators explain the relationship between the selectors.

## Basic Selectors:

- **Element Selector:** Selects HTML elements by their tag name.
  ```css
  p {
    color: blue;
  }
  ```

- **ID Selector:** Selects an element with a specific `id`. IDs must be unique within an HTML document.
  ```css
  #my-id {
    font-size: 20px;
  }
  ```

- **Class Selector:** Selects elements with a specific `class` attribute. Classes can be used on multiple elements.
  ```css
  .my-class {
    background-color: yellow;
  }
  ```

- **Universal Selector:** Selects all HTML elements on the page.
  ```css
  * {
    margin: 0;
    padding: 0;
  }
  ```

- **Attribute Selector:** Selects elements with a specific attribute or attribute value.
  ```css
  [target] {
    border: 1px solid black;
  }
  a[href="https://www.example.com"] {
    color: green;
  }
  ```

## Combinators:

Combinators are used to combine two or more selectors in a way that defines a relationship between them.

- **Descendant Selector (space):** Selects all elements that are descendants of a specified element.
  ```css
  div p {
    color: red;
  } /* Selects all <p> elements inside <div> elements */
  ```

- **Child Selector (`>`):** Selects all elements that are direct children of a specified element.
  ```css
  div > p {
    color: green;
  } /* Selects all <p> elements where the parent is a <div> */
  ```

- **Adjacent Sibling Selector (`+`):** Selects an element that is immediately preceded by a specified element.
  ```css
  div + p {
    margin-top: 20px;
  } /* Selects the first <p> element that is immediately preceded by a <div> */
  ```

- **General Sibling Selector (`~`):** Selects all elements that are siblings of a specified element.
  ```css
  div ~ p {
    background-color: lightblue;
  } /* Selects all <p> elements that are siblings of a <div> */
  ```

## What you will learn:

- How to target specific HTML elements using various CSS selectors.
- Understanding the different types of selectors (element, ID, class, universal, attribute).
- How to use combinators to define relationships between selectors for more precise targeting.

## Further Reading:

- [MDN Web Docs: CSS selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Selectors)
- [W3Schools: CSS Selectors](https://www.w3schools.com/css/css_selectors.asp)