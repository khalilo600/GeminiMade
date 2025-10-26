# 08 - Grid

CSS Grid Layout is a two-dimensional layout system for the web. It allows you to arrange content into rows and columns, making it incredibly powerful for designing complex, responsive web page layouts. Unlike Flexbox (which is one-dimensional), Grid can handle both rows and columns simultaneously.

## Grid Container and Grid Items:

Similar to Flexbox, CSS Grid involves a **grid container** (the parent element) and **grid items** (the direct children of the grid container).

To create a grid container, set the `display` property to `grid` or `inline-grid`:

```css
.container {
  display: grid; /* or inline-grid */
}
```

## Properties for the Grid Container:

- **`grid-template-columns`:** Defines the number and width of columns in the grid.
  - Can use fixed units (px), flexible units (fr), percentages (%), or `auto`.

  ```css
  .container {
    grid-template-columns: 100px 1fr 2fr; /* 3 columns: 100px, 1 part, 2 parts */
    grid-template-columns: repeat(3, 1fr); /* 3 equal columns */
  }
  ```

- **`grid-template-rows`:** Defines the number and height of rows in the grid.

  ```css
  .container {
    grid-template-rows: auto 100px; /* 2 rows: auto height, 100px height */
  }
  ```

- **`grid-gap` (or `grid-row-gap`, `grid-column-gap`):** Sets the size of the gaps between rows and columns.

  ```css
  .container {
    grid-gap: 10px; /* 10px gap between rows and columns */
    grid-row-gap: 20px; /* 20px gap between rows */
  }
  ```

- **`justify-items`:** Aligns grid items along the row axis (inline axis) within their grid areas.
  - `start`, `end`, `center`, `stretch` (default)

  ```css
  .container {
    justify-items: center;
  }
  ```

- **`align-items`:** Aligns grid items along the column axis (block axis) within their grid areas.
  - `start`, `end`, `center`, `stretch` (default)

  ```css
  .container {
    align-items: center;
  }
  ```

- **`justify-content`:** Aligns the grid within the grid container along the row axis when the total width of the grid is less than the width of the container.
- **`align-content`:** Aligns the grid within the grid container along the column axis when the total height of the grid is less than the height of the container.

## Properties for the Grid Items:

- **`grid-column-start`, `grid-column-end`, `grid-row-start`, `grid-row-end`:** Define the starting and ending lines for a grid item, determining its position and span.

  ```css
  .item-a {
    grid-column-start: 1;
    grid-column-end: 3; /* Spans from column line 1 to 3 */
    grid-row-start: 1;
    grid-row-end: 2;
  }
  ```

- **`grid-column` (shorthand):** `grid-column: start-line / end-line;`
- **`grid-row` (shorthand):** `grid-row: start-line / end-line;`

  ```css
  .item-a {
    grid-column: 1 / span 2; /* Starts at line 1, spans 2 columns */
    grid-row: 1;
  }
  ```

- **`grid-area`:** A shorthand for `grid-row-start`, `grid-column-start`, `grid-row-end`, and `grid-column-end`.

  ```css
  .item-a {
    grid-area: 1 / 1 / 2 / 3; /* row-start / column-start / row-end / column-end */
  }
  ```

- **`justify-self`:** Aligns an individual grid item inside its grid area along the row axis.
- **`align-self`:** Aligns an individual grid item inside its grid area along the column axis.

## What you will learn:

- The core concepts of CSS Grid (grid container and grid items).
- How to define grid structures using `grid-template-columns` and `grid-template-rows`.
- Positioning and spanning grid items using line-based placement properties.
- Controlling gaps between grid items.
- Aligning grid items and the entire grid within its container.

## Further Reading:

- [MDN Web Docs: CSS Grid Layout](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Grid_Layout)
- [CSS-Tricks: A Complete Guide to CSS Grid](https://css-tricks.com/snippets/css/a-complete-guide-to-grid/)