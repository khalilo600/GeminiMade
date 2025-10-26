# 05 - Typography

Typography in CSS involves styling text to improve readability, visual hierarchy, and overall aesthetic appeal. This module covers properties related to fonts, text alignment, spacing, and decoration.

## Font Properties:

- **`font-family`:** Specifies the font for an element. Always provide fallback fonts.

  ```css
  p {
    font-family: "Helvetica Neue", Helvetica, Arial, sans-serif;
  }
  ```

- **`font-size`:** Sets the size of the text. Can use absolute units (px, pt) or relative units (em, rem, vw, vh, %).

  ```css
  h1 {
    font-size: 2.5em; /* 2.5 times the base font size */
  }
  ```

- **`font-weight`:** Sets the thickness of the characters (e.g., `normal`, `bold`, `lighter`, `bolder`, or numerical values from 100 to 900).

  ```css
  strong {
    font-weight: bold;
  }
  ```

- **`font-style`:** Sets the style of the font (e.g., `normal`, `italic`, `oblique`).

  ```css
  em {
    font-style: italic;
  }
  ```

- **`line-height`:** Sets the height of a line of text. Often used to improve readability.

  ```css
  p {
    line-height: 1.5; /* 1.5 times the font-size */
  }
  ```

- **`font` shorthand:** A shorthand property to set multiple font properties in one declaration.

  ```css
  body {
    font: italic bold 16px/1.5 "Helvetica Neue", sans-serif;
  }
  ```

## Text Properties:

- **`text-align`:** Aligns the text within an element (`left`, `right`, `center`, `justify`).

  ```css
  h1 {
    text-align: center;
  }
  ```

- **`text-decoration`:** Specifies the decoration added to text (`none`, `underline`, `overline`, `line-through`).

  ```css
  a {
    text-decoration: none; /* Remove underline from links */
  }
  ```

- **`text-transform`:** Controls the capitalization of text (`none`, `uppercase`, `lowercase`, `capitalize`).

  ```css
  h2 {
    text-transform: uppercase;
  }
  ```

- **`letter-spacing`:** Increases or decreases the space between characters.

  ```css
  h1 {
    letter-spacing: 2px;
  }
  ```

- **`word-spacing`:** Increases or decreases the space between words.

  ```css
  p {
    word-spacing: 5px;
  }
  ```

- **`text-shadow`:** Adds shadow to text.

  ```css
  h1 {
    text-shadow: 2px 2px 4px #000000;
  }
  ```

## What you will learn:

- How to choose and apply different fonts using `font-family`.
- Controlling text size, weight, and style.
- Adjusting line height, letter spacing, and word spacing for readability.
- Aligning and decorating text.
- Using the `font` shorthand property.

## Further Reading:

- [MDN Web Docs: CSS fonts](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Fonts)
- [MDN Web Docs: Text and font styles](https://developer.mozilla.org/en-US/docs/Learn/CSS/Styling_text/Fundamentals)