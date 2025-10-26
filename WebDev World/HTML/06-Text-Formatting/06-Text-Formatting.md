# 06 - Text Formatting

HTML provides several elements for formatting text, allowing you to give special meaning or appearance to parts of your content.

## Common Text Formatting Elements:

- `<b>` and `<strong>`: Used for bold text. `<strong>` conveys stronger importance.
- `<i>` and `<em>`: Used for italic text. `<em>` conveys emphasis.
- `<mark>`: Highlights text.
- `<small>`: Makes text smaller.
- `<del>`: Marks text as deleted.
- `<ins>`: Marks text as inserted.
- `<sub>`: Subscript text.
- `<sup>`: Superscript text.

## Examples:

```html
<p>This is <b>bold</b> text.</p>
<p>This is <strong>important</strong> text.</p>
<p>This is <i>italic</i> text.</p>
<p>This is <em>emphasized</em> text.</p>
<p>You should <mark>highlight</mark> this.</p>
<p>This is <small>small</small> text.</p>
<p>My favorite color is <del>blue</del> <ins>red</ins>.</p>
<p>H<sub>2</sub>O</p>
<p>E=mc<sup>2</sup></p>
```

## What you will learn:

- How to use various HTML tags to format text.
- Understanding the semantic differences between similar tags (e.g., `<b>` vs. `<strong>`).
- Improving readability and conveying meaning through text formatting.
- **Detailed breakdown of each text formatting element and its purpose.**
- **Accessibility implications of using different formatting tags.**
- **Best practices for semantic text formatting.**

## Detailed Learning Content:

HTML offers a variety of elements to format text, not just visually, but also semantically. Understanding the difference between visual formatting and semantic meaning is crucial for creating accessible and well-structured web content.

### How to Use Various HTML Tags to Format Text

Here's a breakdown of common text formatting elements, their visual effects, and their semantic meanings:

#### `<b>` (Bold Text) vs. `<strong>` (Strong Importance)

-   **`<b>` (Bold Text):** Represents a span of text to which attention is being drawn for utilitarian purposes without conveying any extra importance. It's purely presentational.
    ```html
    <p>This is a <b>bold</b> word.</p>
    ```
-   **`<strong>` (Strong Importance):** Indicates that its content has strong importance, seriousness, or urgency. Browsers typically render it as bold, but its primary purpose is semantic.
    ```html
    <p><strong>Warning:</strong> Do not proceed without supervision.</p>
    ```
    **Semantic Difference:** Use `<strong>` when the text is genuinely important (e.g., a warning, a key term). Use `<b>` when you want to bold text for visual emphasis without adding semantic importance (e.g., product names in a review).

#### `<i>` (Italic Text) vs. `<em>` (Emphasized Text)

-   **`<i>` (Italic Text):** Represents a span of text in an alternate voice or mood, or otherwise offset from the normal prose, such as a technical term, a foreign phrase, or a thought. It's purely presentational.
    ```html
    <p>The scientific name for humans is <i>Homo sapiens</i>.</p>
    ```
-   **`<em>` (Emphasized Text):** Represents stress emphasis. The `<em>` element can be nested, with each nesting level indicating a greater degree of emphasis. Browsers typically render it as italic, but its primary purpose is semantic.
    ```html
    <p>I <em>really</em> need to finish this task.</p>
    ```
    **Semantic Difference:** Use `<em>` when you want to emphasize a word or phrase to change the meaning of a sentence. Use `<i>` when you want to italicize text for visual distinction without adding semantic emphasis (e.g., book titles, foreign words).

#### `<mark>` (Marked/Highlighted Text)

-   **`<mark>`:** Represents text which is marked or highlighted for reference or notation purposes, due to its relevance in the enclosing context.
    ```html
    <p>Search results for "HTML": The <mark>HTML</mark> document structure is crucial.</p>
    ```

#### `<small>` (Smaller Text)

-   **`<small>`:** Represents side comments and small print, like copyright and legal text, independent of its presentation. Browsers typically render it as smaller text.
    ```html
    <footer><p>&copy; 2023 My Website. <small>All rights reserved.</small></p></footer>
    ```

#### `<del>` (Deleted Text) and `<ins>` (Inserted Text)

-   **`<del>`:** Represents a range of text that has been deleted from a document. Browsers typically strike a line through deleted text.
-   **`<ins>`:** Represents a range of text that has been added to a document. Browsers typically underline inserted text.
    ```html
    <p>The price was <del>$19.99</del> <ins>$14.99</ins>.</p>
    ```

#### `<sub>` (Subscript Text) and `<sup>` (Superscript Text)

-   **`<sub>`:** Represents subscript text, which is displayed half a character below the normal line and is sometimes rendered in a smaller font. Used for chemical formulas, mathematical expressions, etc.
    ```html
    <p>Water is H<sub>2</sub>O.</p>
    ```
-   **`<sup>`:** Represents superscript text, which is displayed half a character above the normal line and is sometimes rendered in a smaller font. Used for footnotes, exponents, ordinal numbers, etc.
    ```html
    <p>E=mc<sup>2</sup></p>
    <p>The 1<sup>st</sup> of January.</p>
    ```

#### Other Useful Text Formatting Elements:

-   `<abbr>`: Represents an abbreviation or acronym. The `title` attribute can provide the full description.
    ```html
    <p>The <abbr title="World Wide Web">WWW</abbr> was invented by Tim Berners-Lee.</p>
    ```
-   `<cite>`: Represents the title of a creative work (e.g., a book, a song, a film).
    ```html
    <p>As stated in <cite>The Hitchhiker's Guide to the Galaxy</cite>.</p>
    ```
-   `<code>`: Represents a short fragment of computer code.
    ```html
    <p>The function is `console.log()`.</p>
    ```
-   `<kbd>`: Represents user input, typically from a keyboard.
    ```html
    <p>Press <kbd>Ctrl</kbd> + <kbd>C</kbd> to copy.</p>
    ```
-   `<samp>`: Represents sample output from a computer program.
    ```html
    <p>The program returned: <samp>Error: File not found.</samp></p>
    ```
-   `<var>`: Represents a variable in a mathematical expression or programming context.
    ```html
    <p>The equation is <var>x</var> + <var>y</var> = <var>z</var>.</p>
    ```

### Improving Readability and Conveying Meaning Through Text Formatting

Effective text formatting goes beyond just making text look good; it enhances readability, improves accessibility, and conveys semantic meaning.

**Best Practices:**
-   **Use semantic tags:** Always prefer `<strong>` over `<b>` and `<em>` over `<i>` when you intend to convey importance or emphasis, respectively. This helps screen readers and other assistive technologies interpret your content correctly.
-   **Avoid over-formatting:** Too much bold, italic, or highlighted text can make a page difficult to read and can dilute the impact of genuinely important information.
-   **Consistency:** Maintain a consistent approach to text formatting throughout your website.
-   **Accessibility:** Ensure that your formatting choices do not hinder accessibility. For example, relying solely on color to convey meaning can be problematic for users with color blindness.
-   **CSS for visual styling:** For purely visual changes (e.g., making text bold without semantic importance), it's often better to use CSS properties like `font-weight: bold;` rather than HTML tags like `<b>`.

### Accessibility Implications

-   **Screen Readers:** Semantic tags like `<strong>` and `<em>` are often announced differently by screen readers, giving context to the user. Purely presentational tags like `<b>` and `<i>` might not be announced with the same emphasis.
-   **Clarity:** Using appropriate tags helps users with cognitive disabilities understand the structure and meaning of the content more easily.

## Further Reading:

- [MDN Web Docs: HTML text-level semantics](https://developer.mozilla.org/en-US/docs/Web/HTML/Element#text-level_semantics)
- [W3Schools HTML Text Formatting](https://www.w3schools.com/html/html_formatting.asp)
- [HTML Living Standard: Text-level semantics](https://html.spec.whatwg.org/multipage/text-level-semantics.html)
- [Web Accessibility Initiative (WAI) - Text Alternatives](https://www.w3.org/WAI/fundamentals/accessibility-principles/#text-alternatives)