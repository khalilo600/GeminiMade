# 19 - Performance and Optimization

Optimizing CSS for performance is crucial for fast-loading and smooth-running web applications. Slow rendering, large file sizes, and inefficient styles can significantly degrade user experience. This module covers best practices and techniques to write performant CSS.

## Key Areas for CSS Performance Optimization:

1.  **Minimize HTTP Requests:**
    - **Combine CSS files:** Reduce the number of separate CSS files to fewer HTTP requests.
    - **CSS Sprites:** Combine multiple small images into one larger image to reduce image requests.
    - **Icon Fonts/SVG:** Use icon fonts (like Font Awesome) or SVG icons instead of separate image files.

2.  **Minify and Compress CSS:**
    - **Minification:** Remove unnecessary characters (whitespace, comments) from CSS code without changing its functionality.
    - **Compression (Gzip):** Configure your server to compress CSS files before sending them to the browser.

3.  **Optimize CSS Delivery:**
    - **`link` in `<head>`:** Place `<link>` tags for CSS in the `<head>` of your HTML to allow the browser to start rendering styles as early as possible.
    - **Avoid `@import`:** `@import` directives in CSS download stylesheets sequentially, blocking parallel downloads. Use `<link>` tags instead.
    - **Critical CSS:** For above-the-fold content, extract the critical CSS and inline it directly into the HTML `<head>` to allow for immediate rendering. Load the rest of the CSS asynchronously.

4.  **Write Efficient Selectors:**
    - **Avoid overly complex selectors:** Browsers read selectors from right to left. Complex selectors can be slow.
    - **Prefer class and ID selectors:** They are generally faster than attribute, pseudo-class, or descendant selectors because they are more direct.
    - **Avoid universal selectors (`*`):** They select every element, which can be inefficient.
    - **Don't qualify ID or class selectors:** `div#myId` or `ul.myClass` is less efficient than just `#myId` or `.myClass` if the ID/class is unique enough.

5.  **Reduce Redundancy and Manage Specificity:**
    - **Modular CSS:** Use methodologies like BEM or CSS Modules to create isolated and reusable components, reducing redundancy.
    - **Be mindful of specificity:** Overly specific selectors can lead to larger file sizes and make overriding styles difficult.

6.  **Avoid Large Layout Reflows/Repaints:**
    - When you change properties that affect an element's geometry (like `width`, `height`, `top`, `left`), the browser may have to re-render the entire or part of the page (reflow/layout).
    - Changing properties like `transform` or `opacity` often results in composite-only updates, which are less performance-intensive (repaints without reflows).

7.  **Remove Unused CSS:**
    - Over time, stylesheets can accumulate unused rules. Tools can help identify and remove these, significantly reducing file size.

## Tools for Optimization:

- **Linters:** Stylelint, CSS Lint.
- **Minifiers:** cssnano, clean-css.
- **Unused CSS removers:** PurgeCSS, UnCSS.
- **Browser Developer Tools:** Performance tab, Audits tab (Lighthouse) to identify bottlenecks.

## What you will learn:

- Strategies to reduce CSS file size and HTTP requests.
- Techniques for optimizing CSS delivery and parsing.
- How to write efficient and performant CSS selectors.
- Understanding the impact of reflows and repaints on performance.
- Tools and services available for CSS analysis and optimization.

## Further Reading:

- [Google Developers: Optimize CSS Delivery](https://developers.google.com/speed/docs/insights/OptimizeCSSDelivery)
- [Web.dev: Minify CSS](https://web.dev/minify-css/)
- [MDN Web Docs: Web performance](https://developer.mozilla.org/en-US/docs/Web/Performance)