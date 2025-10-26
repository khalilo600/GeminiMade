# 14 - Accessibility

Web accessibility (often abbreviated as a11y) means that websites, tools, and technologies are designed and developed so that people with disabilities can use them. This includes people with visual, auditory, physical, speech, cognitive, and neurological disabilities.

## Why is Accessibility Important?

- **Inclusivity:** Ensures that everyone, regardless of ability, can access and interact with your content.
- **Legal Requirements:** Many countries have laws requiring websites to be accessible.
- **Improved SEO:** Many accessibility best practices also improve Search Engine Optimization.
- **Better User Experience:** Accessible websites are often more usable for everyone, including those without disabilities.

## Key Accessibility Principles (WCAG):

The Web Content Accessibility Guidelines (WCAG) are the most widely accepted standard for web accessibility. They are based on four main principles:

1.  **Perceivable:** Information and user interface components must be presentable to users in ways they can perceive.
2.  **Operable:** User interface components and navigation must be operable.
3.  **Understandable:** Information and the operation of user interface must be understandable.
4.  **Robust:** Content must be robust enough that it can be interpreted reliably by a wide variety of user agents, including assistive technologies.

## HTML Best Practices for Accessibility:

- **Semantic HTML:** Use appropriate semantic elements (`<header>`, `<nav>`, `<main>`, `<article>`, `<footer>`, etc.) to give meaning to your content.
- **`alt` attribute for images:** Always provide descriptive `alt` text for `<img>` tags.
- **Keyboard Navigation:** Ensure all interactive elements are reachable and operable using only the keyboard.
- **Form Labels:** Associate labels with form controls using the `for` and `id` attributes.
- **Color Contrast:** Ensure sufficient color contrast between text and background.
- **ARIA Attributes:** Use ARIA (Accessible Rich Internet Applications) attributes when native HTML semantics are not sufficient (e.g., for custom widgets).

## Example (Accessible Form Field):

```html
<label for="email">Email:</label>
<input type="email" id="email" name="email" aria-describedby="email-help">
<div id="email-help">We'll never share your email with anyone else.</div>
```

## What you will learn:

- The definition and importance of web accessibility.
- The four main principles of WCAG.
- Practical HTML techniques to make your web pages more accessible.
- Tools and resources for checking accessibility.

## Further Reading:

- [MDN Web Docs: Accessibility](https://developer.mozilla.org/en-US/docs/Web/Accessibility)
- [Web Content Accessibility Guidelines (WCAG) Overview](https://www.w3.org/WAI/standards-guidelines/wcag/)