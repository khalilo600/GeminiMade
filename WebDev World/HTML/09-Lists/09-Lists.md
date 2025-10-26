# 09 - Lists

HTML lists allow you to group a set of related items in lists. There are three main types of lists: unordered, ordered, and description lists.

## Unordered Lists (`<ul>`):

An unordered list starts with the `<ul>` tag. Each list item starts with the `<li>` tag. List items are marked with bullets (small black circles) by default.

```html
<ul>
  <li>Coffee</li>
  <li>Tea</li>
  <li>Milk</li>
</ul>
```

## Ordered Lists (`<ol>`):

An ordered list starts with the `<ol>` tag. Each list item starts with the `<li>` tag. List items are marked with numbers by default.

```html
<ol>
  <li>First item</li>
  <li>Second item</li>
  <li>Third item</li>
</ol>
```

## Description Lists (`<dl>`):

A description list is a list of terms, with a description of each term. The `<dl>` tag defines the description list, the `<dt>` tag defines the term (name), and the `<dd>` tag describes each term.

```html
<dl>
  <dt>Coffee</dt>
  <dd>- black hot drink</dd>
  <dt>Milk</dt>
  <dd>- white cold drink</dd>
</dl>
```

## What you will learn:

- How to create unordered lists for items where order doesn't matter.
- How to create ordered lists for sequential items.
- How to create description lists for terms and their definitions.
- Nesting lists within each other.

## Further Reading:

- [MDN Web Docs: HTML lists](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/ul)
- [MDN Web Docs: HTML lists](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/ol)
- [MDN Web Docs: HTML lists](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/dl)