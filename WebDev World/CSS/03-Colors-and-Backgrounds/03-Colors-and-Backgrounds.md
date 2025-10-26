# 03 - Colors and Backgrounds

Colors and backgrounds are fundamental CSS properties used to enhance the visual appeal and readability of web pages. They allow you to control the color of text, elements, and the background of various sections.

## Colors:

Text color is set using the `color` property.

```css
p {
  color: red; /* Using color name */
}
h1 {
  color: #00ff00; /* Using hexadecimal value */
}
span {
  color: rgb(0, 0, 255); /* Using RGB value */
}
div {
  color: rgba(255, 0, 0, 0.5); /* Using RGBA value (with alpha for transparency) */
}
```

- **Color Names:** `red`, `blue`, `green`, `black`, `white`, etc.
- **Hexadecimal Values:** `#RRGGBB` (e.g., `#FF0000` for red).
- **RGB Values:** `rgb(red, green, blue)` (e.g., `rgb(255, 0, 0)` for red).
- **RGBA Values:** `rgba(red, green, blue, alpha)` (alpha controls transparency, 0.0 is fully transparent, 1.0 is fully opaque).
- **HSL/HSLA Values:** `hsl(hue, saturation, lightness)` / `hsla(hue, saturation, lightness, alpha)`.

## Backgrounds:

Background properties allow you to control the background of elements.

- **`background-color`:** Sets the background color of an element.

  ```css
  body {
    background-color: lightblue;
  }
  ```

- **`background-image`:** Sets an image as the background.

  ```css
  div {
    background-image: url('path/to/image.png');
  }
  ```

- **`background-repeat`:** Controls how a background image is repeated.

  ```css
  div {
    background-image: url('path/to/image.png');
    background-repeat: no-repeat; /* repeat-x, repeat-y, round, space */
  }
  ```

- **`background-position`:** Sets the starting position of a background image.

  ```css
  div {
    background-image: url('path/to/image.png');
    background-position: center top;
  }
  ```

- **`background-size`:** Specifies the size of the background image.

  ```css
  div {
    background-image: url('path/to/image.png');
    background-size: cover; /* contain, 100% 100%, 50px 50px */
  }
  ```

- **`background` shorthand:** A shorthand property to set all background properties in one declaration.

  ```css
  div {
    background: #ffffff url('path/to/image.png') no-repeat center center / cover;
  }
  ```

## What you will learn:

- How to apply colors to text and elements using various color formats.
- How to set background colors and images.
- Controlling background image repetition, position, and size.
- Using the `background` shorthand property for efficiency.

## Further Reading:

- [MDN Web Docs: color](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
- [MDN Web Docs: background](https://developer.mozilla.org/en-US/docs/Web/CSS/background)