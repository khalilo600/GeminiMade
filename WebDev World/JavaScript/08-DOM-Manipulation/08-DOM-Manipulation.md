# 08 - DOM Manipulation

The Document Object Model (DOM) is a programming interface for web documents. It represents the page structure as a tree of objects, where each object corresponds to a part of the document (e.g., elements, attributes, text). JavaScript can interact with this DOM tree to dynamically change the content, structure, and style of a web page.

## What is the DOM?

- The DOM is a platform- and language-neutral interface that allows programs and scripts to dynamically access and update the content, structure, and style of documents.
- When a web page is loaded, the browser creates a Document Object Model of the page.
- The HTML DOM model is constructed as a tree of Objects:

  ```
  Document
  ├── html
  │   ├── head
  │   │   └── title
  │   └── body
  │       ├── h1
  │       └── p
  ```

## Selecting Elements:

To manipulate an element, you first need to select it.

- **`document.getElementById("id")`:** Selects a single element by its ID.

  ```javascript
  const myElement = document.getElementById("myId");
  ```

- **`document.getElementsByClassName("class")`:** Selects all elements with a specific class name (returns an HTMLCollection).

  ```javascript
  const elements = document.getElementsByClassName("myClass");
  ```

- **`document.getElementsByTagName("tag")`:** Selects all elements with a specific tag name (returns an HTMLCollection).

  ```javascript
  const paragraphs = document.getElementsByTagName("p");
  ```

- **`document.querySelector("selector")`:** Selects the first element that matches a specified CSS selector.

  ```javascript
  const firstDiv = document.querySelector("div");
  const specificElement = document.querySelector("#myId .myClass");
  ```

- **`document.querySelectorAll("selector")`:** Selects all elements that match a specified CSS selector (returns a NodeList).

  ```javascript
  const allDivs = document.querySelectorAll("div");
  ```

## Modifying Elements:

Once an element is selected, you can modify its properties.

- **`innerHTML`:** Gets or sets the HTML content of an element.

  ```javascript
  myElement.innerHTML = "New <strong>content</strong>";
  ```

- **`textContent`:** Gets or sets the text content of an element (strips HTML tags).

  ```javascript
  myElement.textContent = "New plain text";
  ```

- **`setAttribute("attribute", "value")`:** Sets the value of an attribute.
- **`getAttribute("attribute")`:** Gets the value of an attribute.

  ```javascript
  myImage.setAttribute("src", "new-image.jpg");
  const imgSrc = myImage.getAttribute("src");
  ```

- **`style` property:** Directly manipulate inline styles.

  ```javascript
  myElement.style.color = "blue";
  myElement.style.backgroundColor = "lightgray";
  ```

- **`classList` property:** Add, remove, or toggle CSS classes.

  ```javascript
  myElement.classList.add("active");
  myElement.classList.remove("inactive");
  myElement.classList.toggle("highlight");
  ```

## Creating and Removing Elements:

- **`document.createElement("tagName")`:** Creates a new HTML element.
- **`document.createTextNode("text")`:** Creates a new text node.
- **`element.appendChild(childElement)`:** Adds a child element to an element.
- **`element.removeChild(childElement)`:** Removes a child element from an element.

```javascript
const newDiv = document.createElement("div");
const newText = document.createTextNode("This is a new div.");
newDiv.appendChild(newText);
document.body.appendChild(newDiv);

// To remove
// document.body.removeChild(newDiv);
```

## What you will learn:

- Understanding the Document Object Model (DOM) and its tree structure.
- Various methods for selecting HTML elements using JavaScript.
- How to modify element content, attributes, and styles dynamically.
- Creating new elements and appending them to the DOM.
- Removing elements from the DOM.

## Further Reading:

- [MDN Web Docs: Introduction to the DOM](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Introduction)
- [W3Schools: HTML DOM Introduction](https://www.w3schools.com/js/js_htmldom_intro.asp)