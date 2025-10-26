# 06 - Display and Positioning

Understanding the `display` property and `position` property is crucial for controlling the layout and arrangement of elements on a web page. These properties dictate how elements behave in the document flow.

## The `display` Property:

The `display` property specifies the display behavior of an element. Common values include:

- **`block`:** Elements take up the full width available, and start on a new line. Examples: `<div>`, `<p>`, `<h1>`.

  ```css
  div {
    display: block;
  }
  ```

- **`inline`:** Elements only take up as much width as necessary, and do not start on a new line. `width` and `height` properties have no effect. Examples: `<span>`, `<a>`, `<img>`.

  ```css
  span {
    display: inline;
  }
  ```

- **`inline-block`:** Elements are displayed inline, but you can set `width` and `height` values. They respect top/bottom margins and padding.

  ```css
  .button {
    display: inline-block;
    width: 100px;
    height: 30px;
  }
  ```

- **`none`:** The element is completely removed from the document flow and is not displayed.

  ```css
  .hidden {
    display: none;
  }
  ```

- **`flex` and `grid`:** These values are used for more advanced layout techniques and will be covered in dedicated modules.

## The `position` Property:

The `position` property specifies the type of positioning method used for an element. It works with `top`, `right`, `bottom`, and `left` properties.

- **`static` (default):** Elements are positioned according to the normal flow of the document. `top`, `right`, `bottom`, `left` have no effect.

  ```css
  .element {
    position: static;
  }
  ```

- **`relative`:** The element is positioned relative to its normal position. `top`, `right`, `bottom`, `left` values move the element away from its normal position.

  ```css
  .element {
    position: relative;
    top: 20px;
    left: 30px;
  }
  ```

- **`absolute`:** The element is positioned relative to its nearest positioned ancestor (an ancestor with `position` other than `static`). If no such ancestor exists, it's positioned relative to the initial containing block (the `<html>` element).

  ```css
  .parent {
    position: relative;
  }
  .child {
    position: absolute;
    top: 0;
    right: 0;
  }
  ```

- **`fixed`:** The element is positioned relative to the viewport, meaning it always stays in the same place even if the page is scrolled. `top`, `right`, `bottom`, `left` values are relative to the viewport.

  ```css
  .navbar {
    position: fixed;
    top: 0;
    width: 100%;
  }
  ```

- **`sticky`:** The element is positioned based on the user's scroll position. It behaves like `relative` until a certain scroll position is met, then it becomes `fixed`.

  ```css
  .header {
    position: sticky;
    top: 0;
  }
  ```

## What you will learn:

- The different values of the `display` property and their impact on element layout.
- How to use `position` property values (`static`, `relative`, `absolute`, `fixed`, `sticky`) to control element placement.
- Understanding the relationship between `position` and `top`, `right`, `bottom`, `left` properties.
- When to use each `display` and `position` value for effective page layout.

## Further Reading:

- [MDN Web Docs: display](https://developer.mozilla.org/en-US/docs/Web/CSS/display)
- [MDN Web Docs: position](https://developer.mozilla.org/en-US/docs/Web/CSS/position)