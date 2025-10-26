# 18 - CSS Functions

CSS functions are special values that perform calculations, transformations, or other operations to produce a CSS value. They allow for more dynamic and flexible styling, especially when dealing with responsive design, complex layouts, or mathematical operations.

## Common CSS Functions:

1.  **`calc()`:**
    - Performs mathematical calculations (addition, subtraction, multiplication, division) to determine CSS property values. It's incredibly useful for mixing different units.

    ```css
    .sidebar {
      width: calc(100% - 200px); /* 100% of parent width minus 200px */
    }

    .box {
      height: calc(100vh - 50px); /* Full viewport height minus 50px */
      padding: calc(1em + 10px);
    }
    ```

2.  **`var()`:**
    - Retrieves the value of a custom property (CSS variable). We covered this in the CSS Variables module.

    ```css
    :root {
      --primary-color: #007bff;
    }
    .button {
      background-color: var(--primary-color);
    }
    ```

3.  **`url()`:**
    - Used to specify the path to an external resource, most commonly for background images or fonts.

    ```css
    body {
      background-image: url('../images/background.jpg');
    }
    @font-face {
      font-family: 'MyCustomFont';
      src: url('fonts/MyCustomFont.woff2') format('woff2');
    }
    ```

4.  **Color Functions (`rgb()`, `rgba()`, `hsl()`, `hsla()`):**
    - Used to define colors using different color models. `rgba()` and `hsla()` include an alpha channel for transparency.

    ```css
    .element {
      background-color: rgba(255, 0, 0, 0.7); /* Red with 70% opacity */
      color: hsl(120, 100%, 50%); /* Green */
    }
    ```

5.  **Transform Functions (`translate()`, `rotate()`, `scale()`, `skew()`):**
    - Used with the `transform` property to apply 2D or 3D transformations to an element.

    ```css
    .box {
      transform: translateX(50px) rotate(45deg) scale(1.2);
    }
    ```

6.  **`min()`, `max()`, `clamp()`:**
    - **`min(val1, val2, ...)`:** Returns the smallest (most negative) value from a comma-separated list of expressions.
    - **`max(val1, val2, ...)`:** Returns the largest (most positive) value from a comma-separated list of expressions.
    - **`clamp(min, val, max)`:** Clamps a value between an upper and lower bound. It takes three arguments: a minimum value, a preferred value, and a maximum allowed value.

    ```css
    h1 {
      font-size: clamp(2rem, 5vw, 4rem); /* Min 2rem, preferred 5vw, max 4rem */
    }
    .container {
      width: min(90%, 1200px); /* Max width 1200px, otherwise 90% */
    }
    ```

7.  **`attr()`:**
    - Retrieves the value of an HTML attribute of the selected element. Primarily used with pseudo-elements.

    ```css
    a::after {
      content: " (" attr(href) ")";
    }
    ```

## What you will learn:

- How to use `calc()` for dynamic sizing and positioning.
- Re-emphasizing the use of `var()` for CSS variables.
- Understanding `url()` for external resources.
- Applying `transform` functions for visual effects.
- Utilizing `min()`, `max()`, and `clamp()` for more robust responsive typography and layouts.

## Further Reading:

- [MDN Web Docs: CSS functions](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Functions)
- [CSS-Tricks: The `calc()` function](https://css-tricks.com/a-complete-guide-to-calc/)
- [CSS-Tricks: `min()`, `max()`, and `clamp()`](https://css-tricks.com/min-max-and-clamp-css-functions/)