# 04 - Box Model

In CSS, every element is considered a rectangular box. This "box model" describes how elements are rendered on a web page, including their content, padding, border, and margin.

## Components of the Box Model:

1.  **Content:** The actual content of the element, such as text, images, or other media. Its dimensions are controlled by `width` and `height` properties.

2.  **Padding:** The space between the content and the border. It pushes the border outwards from the content. Padding is transparent and takes the background color of the element.
    - `padding-top`, `padding-right`, `padding-bottom`, `padding-left`
    - `padding` (shorthand: `padding: 10px;` or `padding: 10px 20px;` or `padding: 10px 20px 30px;` or `padding: 10px 20px 30px 40px;`)

3.  **Border:** A line that goes around the padding and content. You can control its `width`, `style`, and `color`.
    - `border-width`, `border-style`, `border-color`
    - `border` (shorthand: `border: 1px solid black;`)
    - `border-radius` for rounded corners.

4.  **Margin:** The space outside the border. It pushes other elements away from the current element. Margins are transparent.
    - `margin-top`, `margin-right`, `margin-bottom`, `margin-left`
    - `margin` (shorthand: `margin: 10px;` or `margin: 10px 20px;` etc.)
    - `margin: auto;` is often used to horizontally center a block element.

## Visual Representation:

```
+-----------------------------------+
|             Margin                |
|  +-----------------------------+  |
|  |           Border            |  |
|  |  +-----------------------+  |  |
|  |  |        Padding        |  |  |
|  |  |  +-----------------+  |  |  |
|  |  |  |     Content     |  |  |  |
|  |  |  |                 |  |  |  |
|  |  |  +-----------------+  |  |  |
|  |  +-----------------------+  |  |
|  +-----------------------------+  |
+-----------------------------------+
```

## `box-sizing` Property:

By default, `width` and `height` properties only apply to the content area. The `box-sizing` property allows you to change this behavior:

- `content-box` (default): `width` and `height` only include the content.
- `border-box`: `width` and `height` include content, padding, and border.

```css
.element {
  box-sizing: border-box;
  width: 100px;
  padding: 10px;
  border: 5px solid black; /* Total width will be 100px */
}
```

## What you will learn:

- Understanding the components of the CSS box model (content, padding, border, margin).
- How to control each component using CSS properties.
- The difference between `content-box` and `border-box` for `box-sizing`.
- How the box model affects element sizing and spacing on a web page.

## Further Reading:

- [MDN Web Docs: The box model](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Box_Model/Introduction_to_the_CSS_box_model)
- [W3Schools: CSS Box Model](https://www.w3schools.com/css/css_boxmodel.asp)