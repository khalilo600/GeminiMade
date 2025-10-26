# 07 - Flexbox

Flexbox (Flexible Box Layout) is a one-dimensional layout method for arranging items in rows or columns. It makes it easier to design flexible responsive layout structures without using floats or positioning.

## Flex Container and Flex Items:

Flexbox consists of a **flex container** (the parent element) and **flex items** (the direct children of the flex container).

To create a flex container, set the `display` property to `flex` or `inline-flex`:

```css
.container {
  display: flex; /* or inline-flex */
}
```

## Properties for the Flex Container:

- **`flex-direction`:** Establishes the main-axis, thus defining the direction flex items are placed in the flex container.
  - `row` (default): left to right
  - `row-reverse`: right to left
  - `column`: top to bottom
  - `column-reverse`: bottom to top

  ```css
  .container {
    flex-direction: row;
  }
  ```

- **`justify-content`:** Aligns flex items along the main-axis.
  - `flex-start` (default), `flex-end`, `center`, `space-between`, `space-around`, `space-evenly`

  ```css
  .container {
    justify-content: center;
  }
  ```

- **`align-items`:** Aligns flex items along the cross-axis (perpendicular to the main-axis).
  - `flex-start`, `flex-end`, `center`, `baseline`, `stretch` (default)

  ```css
  .container {
    align-items: center;
  }
  ```

- **`flex-wrap`:** Controls whether flex items are forced onto one line or can wrap onto multiple lines.
  - `nowrap` (default), `wrap`, `wrap-reverse`

  ```css
  .container {
    flex-wrap: wrap;
  }
  ```

- **`align-content`:** Aligns a flex container's lines within the flex container when there is extra space in the cross-axis and `flex-wrap` is set to `wrap` or `wrap-reverse`.
  - `flex-start`, `flex-end`, `center`, `space-between`, `space-around`, `stretch` (default)

  ```css
  .container {
    flex-wrap: wrap;
    align-content: space-around;
  }
  ```

## Properties for the Flex Items:

- **`flex-grow`:** Specifies the ability of a flex item to grow if necessary.
- **`flex-shrink`:** Specifies the ability of a flex item to shrink if necessary.
- **`flex-basis`:** Specifies the initial size of a flex item before any remaining space is distributed.
- **`flex` shorthand:** Sets `flex-grow`, `flex-shrink`, and `flex-basis`.

  ```css
  .item {
    flex: 1; /* flex-grow: 1, flex-shrink: 1, flex-basis: 0% */
  }
  ```

- **`order`:** Specifies the order of a flex item relative to the rest of the flex items inside the same container.

  ```css
  .item-a {
    order: 2;
  }
  .item-b {
    order: 1;
  }
  ```

- **`align-self`:** Overrides the `align-items` value for individual flex items.

  ```css
  .item {
    align-self: flex-end;
  }
  ```

## What you will learn:

- The core concepts of Flexbox (flex container and flex items).
- How to use container properties (`flex-direction`, `justify-content`, `align-items`, `flex-wrap`, `align-content`) to control layout.
- How to use item properties (`flex-grow`, `flex-shrink`, `flex-basis`, `order`, `align-self`) to control individual item behavior.
- Building responsive layouts with Flexbox.

## Further Reading:

- [MDN Web Docs: Basic concepts of flexbox](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Flexible_Box_Layout/Basic_Concepts_of_Flexbox)
- [CSS-Tricks: A Complete Guide to Flexbox](https://css-tricks.com/snippets/css/a-guide-to-flexbox/)