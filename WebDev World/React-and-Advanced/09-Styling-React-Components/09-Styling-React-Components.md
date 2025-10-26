# 09 - Styling React Components

Styling React components is a crucial part of building visually appealing applications. React doesn't dictate a single way to style, offering developers a variety of approaches to integrate CSS into their component-based architecture. This module explores common methods for styling React components.

## Common Styling Approaches:

1.  **Inline Styles:**
    - Apply styles directly to elements using JavaScript objects. Property names are camelCased.
    - Good for dynamic styles based on component state or props.
    - Not ideal for complex styles or media queries.

    ```jsx
    import React, { useState } from 'react';

    function InlineStyledButton() {
      const [isHovered, setIsHovered] = useState(false);

      const buttonStyle = {
        backgroundColor: isHovered ? '#0056b3' : '#007bff',
        color: 'white',
        padding: '10px 20px',
        border: 'none',
        borderRadius: '5px',
        cursor: 'pointer',
        fontSize: '16px',
        transition: 'background-color 0.3s ease',
      };

      return (
        <button
          style={buttonStyle}
          onMouseEnter={() => setIsHovered(true)}
          onMouseLeave={() => setIsHovered(false)}
        >
          Click Me
        </button>
      );
    }
    ```

2.  **CSS Stylesheets (External CSS):**
    - The traditional way to write CSS. You create `.css` files and import them into your React components.
    - Global scope can lead to naming conflicts.

    **`Button.css`:**
    ```css
    .my-button {
      background-color: #28a745;
      color: white;
      padding: 10px 20px;
      border: none;
      border-radius: 5px;
      cursor: pointer;
    }

    .my-button:hover {
      background-color: #218838;
    }
    ```

    **`Button.jsx`:**
    ```jsx
    import React from 'react';
    import './Button.css'; // Import the CSS file

    function ExternalCssButton() {
      return (
        <button className="my-button">
          Styled with External CSS
        </button>
      );
    }
    ```

3.  **CSS Modules:**
    - A solution to scope CSS locally to components, preventing naming conflicts. When you import a CSS Module, it exports an object with the original class names mapped to unique, generated class names.

    **`Button.module.css`:**
    ```css
    .myButton {
      background-color: #ffc107;
      color: #333;
      padding: 10px 20px;
      border: none;
      border-radius: 5px;
      cursor: pointer;
    }

    .myButton:hover {
      background-color: #e0a800;
    }
    ```

    **`Button.jsx`:**
    ```jsx
    import React from 'react';
    import styles from './Button.module.css'; // Import as a JS object

    function CssModuleButton() {
      return (
        <button className={styles.myButton}>
          Styled with CSS Modules
        </button>
      );
    }
    ```

4.  **Styled Components (CSS-in-JS):**
    - A popular library that allows you to write actual CSS code inside your JavaScript files, creating truly encapsulated components.

    ```jsx
    import React from 'react';
    import styled from 'styled-components';

    const StyledButton = styled.button`
      background-color: #dc3545;
      color: white;
      padding: 10px 20px;
      border: none;
      border-radius: 5px;
      cursor: pointer;

      &:hover {
        background-color: #c82333;
      }
    `;

    function StyledComponentButton() {
      return (
        <StyledButton>
          Styled with Styled Components
        </StyledButton>
      );
    }
    ```

## What you will learn:

- Different methods for styling React components.
- How to use inline styles for dynamic styling.
- Integrating traditional external CSS stylesheets.
- Leveraging CSS Modules for local scope and preventing naming conflicts.
- An introduction to CSS-in-JS libraries like Styled Components.
- Choosing the appropriate styling approach for your project.

## Further Reading:

- [React Official Docs: Styling and CSS](https://react.dev/learn/add-styling-to-react-components)
- [CSS-Tricks: A Complete Guide to CSS-in-JS](https://css-tricks.com/a-complete-guide-to-css-in-js/)
- [Styled Components Documentation](https://styled-components.com/docs)