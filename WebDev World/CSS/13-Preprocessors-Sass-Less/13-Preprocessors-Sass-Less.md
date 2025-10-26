# 13 - Preprocessors: Sass & Less

CSS preprocessors are scripting languages that extend the default capabilities of CSS. They allow you to write CSS in a more programmatic way, using features like variables, nested rules, mixins, functions, and more. The most popular preprocessors are Sass (Syntactically Awesome Style Sheets) and Less (Leaner Style Sheets).

## Why Use CSS Preprocessors?

- **Variables:** Define reusable values (colors, fonts, spacing) to maintain consistency and simplify updates.
- **Nesting:** Nest CSS selectors within each other, mimicking the HTML structure, which makes stylesheets more organized and readable.
- **Mixins:** Create reusable blocks of CSS declarations that can be included in multiple rules.
- **Functions:** Perform calculations and manipulate colors or other values.
- **Partials/Imports:** Break down your CSS into smaller, more manageable files and import them into a main file.
- **Operators:** Perform mathematical operations directly within your CSS.

## Sass (SCSS Syntax):

Sass is the most mature, stable, and powerful professional-grade CSS extension language in the world. It has two syntaxes: the original indented syntax (Sass) and SCSS (Sassy CSS), which is a superset of CSS and uses curly braces and semicolons like regular CSS.

### Example (SCSS):

```scss
// Variables
$primary-color: #3498db;
$font-stack: Helvetica, sans-serif;

// Nesting
nav {
  ul {
    margin: 0;
    padding: 0;
    list-style: none;
  }

  li {
    display: inline-block;
    a {
      display: block;
      padding: 6px 12px;
      text-decoration: none;
      color: $primary-color;

      &:hover {
        background-color: $primary-color;
        color: white;
      }
    }
  }
}

// Mixin
@mixin border-radius($radius) {
  -webkit-border-radius: $radius;
  -moz-border-radius: $radius;
  border-radius: $radius;
}

.box {
  @include border-radius(10px);
  background-color: lighten($primary-color, 20%); // Function
}
```

## Less:

Less is a dynamic stylesheet language that is also a superset of CSS. It is similar to Sass but uses JavaScript for compilation.

### Example (Less):

```less
// Variables
@primary-color: #3498db;
@font-stack: Helvetica, sans-serif;

// Nesting
nav {
  ul {
    margin: 0;
    padding: 0;
    list-style: none;
  }

  li {
    display: inline-block;
    a {
      display: block;
      padding: 6px 12px;
      text-decoration: none;
      color: @primary-color;

      &:hover {
        background-color: @primary-color;
        color: white;
      }
    }
  }
}

// Mixin
.border-radius(@radius) {
  -webkit-border-radius: @radius;
  -moz-border-radius: @radius;
  border-radius: @radius;
}

.box {
  .border-radius(10px);
  background-color: lighten(@primary-color, 20%); // Function
}
```

## Compilation:

Both Sass and Less code need to be compiled into standard CSS before browsers can interpret them. This is typically done using command-line tools, build systems (like Gulp or Webpack), or IDE extensions.

## What you will learn:

- The advantages of using CSS preprocessors like Sass and Less.
- How to use variables, nesting, mixins, and functions to write more efficient and maintainable CSS.
- The basic syntax of Sass (SCSS) and Less.
- Understanding the compilation process of preprocessors.

## Further Reading:

- [Sass Official Website](https://sass-lang.com/)
- [Less Official Website](http://lesscss.org/)
- [MDN Web Docs: CSS preprocessors](https://developer.mozilla.org/en-US/docs/Glossary/CSS_preprocessor)