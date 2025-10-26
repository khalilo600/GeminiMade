# 14 - BEM Methodology

BEM (Block, Element, Modifier) is a naming convention for classes in HTML and CSS. It's a highly useful, powerful, and simple methodology that helps you develop a maintainable and scalable front-end codebase. BEM aims to make your CSS more modular, reusable, and easier to understand.

## Core Concepts:

BEM divides the user interface into independent blocks, elements, and modifiers.

1.  **Block (`.block`):**
    - A standalone entity that is meaningful on its own.
    - Examples: `header`, `menu`, `button`, `card`, `form`.
    - Blocks can be nested within each other.
    - Naming: Single word or words separated by hyphens (e.g., `.block-name`).

    ```html
    <div class="card">
      <!-- ... -->
    </div>
    ```

2.  **Element (`.block__element`):**
    - A part of a block that has no standalone meaning and is semantically tied to its block.
    - Examples: `menu item`, `button icon`, `card title`, `form input`.
    - Naming: Block name followed by two underscores and the element name (e.g., `.block-name__element-name`).

    ```html
    <div class="card">
      <h2 class="card__title">Card Title</h2>
      <p class="card__description">Card description.</p>
    </div>
    ```

3.  **Modifier (`.block--modifier` or `.block__element--modifier`):**
    - A flag on a block or an element. It's used to change the appearance, behavior, or state of a block or element.
    - Examples: `button--disabled`, `menu--dark`, `card--featured`, `form__input--error`.
    - Naming: Block or element name followed by two hyphens and the modifier name (e.g., `.block-name--modifier-name`).

    ```html
    <button class="button button--primary">Click Me</button>
    <button class="button button--disabled">Disabled</button>

    <div class="card card--featured">
      <h2 class="card__title card__title--large">Featured Card</h2>
    </div>
    ```

## BEM Naming Convention Summary:

- **Block:** `.block-name`
- **Element:** `.block-name__element-name`
- **Modifier:** `.block-name--modifier-name` or `.block-name__element-name--modifier-name`

## Advantages of BEM:

- **Modularity:** Components are independent and reusable.
- **Reusability:** Blocks and elements can be easily reused across different parts of a project.
- **Maintainability:** Clear structure makes it easier to understand and maintain CSS, especially in large teams.
- **Scalability:** Helps manage complexity as projects grow.
- **Clarity:** Class names clearly indicate the purpose and relationship of elements.

## What you will learn:

- The core principles of the BEM methodology (Block, Element, Modifier).
- How to apply BEM naming conventions to your HTML and CSS classes.
- The benefits of using BEM for creating modular, reusable, and maintainable stylesheets.
- Structuring your CSS to reflect the BEM approach.

## Further Reading:

- [BEM Official Website](https://getbem.com/introduction/)
- [CSS-Tricks: BEM 101](https://css-tricks.com/bem-101/)