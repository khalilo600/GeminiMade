# 17 - Advanced Selectors

Building upon basic selectors, this module explores more advanced and powerful CSS selectors that allow for highly specific targeting of elements. These selectors are crucial for writing efficient, maintainable, and less-reliant-on-HTML-structure CSS.

## Attribute Selectors (In-Depth):

We briefly touched upon attribute selectors. Here's a more comprehensive look:

- `[attribute]` : Selects elements with the specified attribute.
- `[attribute="value"]` : Selects elements with the specified attribute and value.
- `[attribute~="value"]` : Selects elements with the specified attribute whose value contains a given word, separated by spaces.
- `[attribute|="value"]` : Selects elements with the specified attribute whose value starts with a given word, followed by a hyphen.
- `[attribute^="value"]` : Selects elements with the specified attribute whose value begins with a specified value.
- `[attribute$="value"]` : Selects elements with the specified attribute whose value ends with a specified value.
- `[attribute*="value"]` : Selects elements with the specified attribute whose value contains a specified value.

```css
/* Selects all <a> elements with a target attribute */
a[target] {
  color: purple;
}

/* Selects all <a> elements with target="_blank" */
a[target="_blank"] {
  font-weight: bold;
}

/* Selects all elements with a class attribute containing the word "test" */
[class~="test"] {
  border: 1px solid blue;
}

/* Selects all elements with a lang attribute starting with "en-" */
[lang|="en"] {
  background-color: lightyellow;
}

/* Selects all <a> elements whose href attribute value begins with "https" */
a[href^="https"] {
  color: green;
}

/* Selects all <a> elements whose href attribute value ends with ".pdf" */
a[href$=".pdf"] {
  text-decoration: underline;
}

/* Selects all <a> elements whose href attribute value contains "example" */
a[href*="example"] {
  background-color: lightgray;
}
```

## Pseudo-classes (In-Depth):

Beyond `:hover`, `:focus`, `:active`, `:first-child`, `:last-child`, `:nth-child(n)`:

- **`:only-child`:** Selects an element that is the only child of its parent.
- **`:empty`:** Selects elements that have no children (including text nodes).
- **`:not(selector)`:** Selects every element that is NOT the specified element/selector.
- **`:nth-of-type(n)`:** Selects elements based on their position among siblings of the same type.
- **`:first-of-type`:** Selects the first sibling of its type.
- **`:last-of-type`:** Selects the last sibling of its type.
- **`:only-of-type`:** Selects an element that is the only sibling of its type.
- **`:checked`:** Selects checked radio buttons or checkboxes.
- **`:disabled` / `:enabled`:** Selects disabled/enabled input elements.
- **`:read-only` / `:read-write`:** Selects input elements that are read-only/read-write.

```css
li:only-child {
  color: red;
}

div:empty {
  height: 20px;
  background-color: lightgray;
}

input[type="checkbox"]:checked + label {
  font-weight: bold;
}

input:disabled {
  background-color: #eee;
}
```

## Combinators (Review):

- **Descendant Selector** (` `)
- **Child Selector** (`>`)
- **Adjacent Sibling Selector** (`+`)
- **General Sibling Selector** (`~`)

## What you will learn:

- Mastering advanced attribute selectors for precise element targeting.
- Utilizing a wider range of pseudo-classes to style elements based on their state, position, and type.
- Combining different selectors to create highly specific and robust CSS rules.
- Writing more declarative and less reliant-on-HTML-structure CSS.

## Further Reading:

- [MDN Web Docs: Attribute selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/Attribute_selectors)
- [MDN Web Docs: Pseudo-classes](https://developer.mozilla.org/en-US/docs/Web/CSS/Pseudo-classes)
- [W3Schools: CSS Advanced Selectors](https://www.w3schools.com/css/css_attribute_selectors.asp)