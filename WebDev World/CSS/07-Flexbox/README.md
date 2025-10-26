# 07-Flexbox

## Description

This folder demonstrates the core concepts and properties of CSS Flexbox, a one-dimensional layout method for arranging items in rows or columns. It covers both container properties (like `flex-direction`, `justify-content`, `align-items`, `flex-wrap`, `align-content`) and item properties (like `flex-grow`, `flex-shrink`, `flex-basis`, `order`, `align-self`).

## Features Demonstrated

*   **Flex Container Properties:**
    *   `display: flex`: Initializes a flex container.
    *   `flex-direction`: Defines the main axis (row or column).
    *   `justify-content`: Aligns items along the main axis.
    *   `align-items`: Aligns items along the cross axis.
    *   `flex-wrap`: Controls whether flex items wrap onto multiple lines.
    *   `align-content`: Aligns flex lines when there is extra space in the cross axis.
*   **Flex Item Properties:**
    *   `flex-grow`: Defines the ability for a flex item to grow if necessary.
    *   `flex-shrink`: Defines the ability for a flex item to shrink if necessary.
    *   `flex-basis`: Defines the default size of an element before the remaining space is distributed.
    *   `flex`: Shorthand for `flex-grow`, `flex-shrink`, and `flex-basis`.
    *   `order`: Controls the order in which flex items appear.
    *   `align-self`: Overrides the `align-items` value for individual flex items.

## Files

*   `index.html`: The main HTML file with a flex container and various flex items.
*   `style.css`: CSS rules to visually illustrate the effects of different Flexbox properties.
*   `script.js`: An empty JavaScript file.
*   `07-Flexbox.md`: The original lesson file.

## How to View

1.  Navigate to this directory.
2.  Open `index.html` in your web browser.
3.  Observe how the layout of the flex items changes with different Flexbox properties.