# 07 - Links and Anchors

Links are fundamental to the web, allowing users to navigate between pages and resources. In HTML, links are created using the `<a>` (anchor) tag.

## Basic Link:

```html
<a href="https://www.example.com">Visit Example.com</a>
```

- `href`: The most important attribute of the `<a>` element, which indicates the link's destination.

## Target Attribute:

The `target` attribute specifies where to open the linked document:

- `_self`: Opens the document in the same window/tab (default).
- `_blank`: Opens the document in a new window/tab.
- `_parent`: Opens the document in the parent frame.
- `_top`: Opens the document in the full body of the window.

```html
<a href="https://www.example.com" target="_blank">Visit Example.com in a new tab</a>
```

## Internal Links (Anchors):

You can link to specific sections within the same page using internal links, also known as anchors. This requires an `id` attribute on the target element.

```html
<!-- Link to a section -->
<a href="#section1">Go to Section 1</a>

<!-- Target section -->
<h2 id="section1">Section 1: Introduction</h2>
```

## What you will learn:

- How to create hyperlinks to external websites.
- How to open links in new tabs or windows.
- How to create internal links (anchors) within the same page.
- Best practices for accessible link text.

## Further Reading:

- [MDN Web Docs: <a> The Anchor element](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/a)