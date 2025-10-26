# 13-Preprocessors (Sass/Less)

## Description

This folder demonstrates the concepts behind CSS preprocessors like Sass and Less. While the preprocessors themselves require a build step, this example shows what the *output* CSS looks like and provides placeholder `.scss` files to illustrate how features like variables, nesting, and mixins are used in the source code.

## Features Demonstrated (Conceptual)

*   **Variables:** Defining reusable values (e.g., colors, fonts) to maintain consistency and simplify changes.
*   **Nesting:** Writing CSS selectors in a nested hierarchy that mirrors the HTML structure, improving readability and organization.
*   **Mixins:** Reusing blocks of CSS declarations to avoid repetition.

## Files

*   `index.html`: The main HTML file with elements styled by the compiled CSS.
*   `style.css`: The *compiled* CSS output, demonstrating the result of using preprocessor features.
*   `_variables.scss`: (Placeholder) Illustrates Sass variable and mixin definitions.
*   `main.scss`: (Placeholder) Illustrates Sass nesting and mixin usage.
*   `script.js`: An empty JavaScript file.
*   `13-Preprocessors-Sass-Less.md`: The original lesson file.

## How to View

1.  Navigate to this directory.
2.  Open `index.html` in your web browser.
3.  Examine `style.css` to see the final CSS output.
4.  Review `_variables.scss` and `main.scss` to understand the *source code* that would generate `style.css` if compiled.

## Note on Compilation

This environment does not perform Sass/Less compilation. The `style.css` file is provided as the *result* of such a compilation. To actually use Sass/Less in a project, you would need to set up a build process (e.g., using Node.js with `node-sass` or `less` packages, or a task runner like Gulp/Webpack).