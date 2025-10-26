# 12 - CSS Variables

CSS custom properties, often referred to as CSS variables, allow you to define reusable values throughout your stylesheets. This makes your CSS more maintainable, flexible, and easier to update, especially for common values like colors, font sizes, or spacing.

## Declaring and Using CSS Variables:

CSS variables are declared with a `--` prefix and are case-sensitive. They are typically defined inside a CSS rule that determines their scope. The `:root` pseudo-class is commonly used to define global variables, making them accessible throughout the entire document.

```css
:root {
  --primary-color: #007bff;
  --secondary-color: #6c757d;
  --spacing-unit: 16px;
}

body {
  font-family: sans-serif;
}

h1 {
  color: var(--primary-color);
  margin-bottom: var(--spacing-unit);
}

p {
  color: var(--secondary-color);
  padding: var(--spacing-unit);
}

.button {
  background-color: var(--primary-color);
  color: white;
  padding: calc(var(--spacing-unit) / 2) var(--spacing-unit);
  border-radius: 5px;
}
```

## Benefits of CSS Variables:

- **Maintainability:** Change a value in one place, and it updates everywhere it's used.
- **Readability:** Gives meaningful names to values, making the CSS easier to understand.
- **Flexibility:** Easily create themes or variations by changing a few variable values.
- **Dynamic Updates:** Can be manipulated with JavaScript, allowing for dynamic styling changes.

## Scope of Variables:

Variables can be scoped to specific elements. For example, if you define a variable within a `.card` class, it will only be available to elements inside that card.

```css
.card {
  --card-bg: #f8f8f8;
  background-color: var(--card-bg);
}

.card-header {
  background-color: var(--card-bg);
}
```

## Fallback Values:

You can provide a fallback value in case the variable is not defined or supported by the browser:

```css
color: var(--undefined-color, black); /* If --undefined-color is not found, use black */
```

## What you will learn:

- How to declare and use CSS custom properties (variables).
- Understanding the benefits of using CSS variables for maintainability and flexibility.
- How to define global and scoped variables.
- Providing fallback values for CSS variables.
- Basic interaction with CSS variables using `calc()`.

## Further Reading:

- [MDN Web Docs: CSS custom properties (variables)](https://developer.mozilla.org/en-US/docs/Web/CSS/Using_CSS_custom_properties)
- [CSS-Tricks: A Complete Guide to Custom Properties](https://css-tricks.com/a-complete-guide-to-custom-properties/)