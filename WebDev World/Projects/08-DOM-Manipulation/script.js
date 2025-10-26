const container = document.getElementById('container');
const addElementBtn = document.getElementById('add-element');
const removeElementBtn = document.getElementById('remove-element');

// 1. Selecting Elements
const heading = document.querySelector('h1');
const textItems = document.querySelectorAll('.text-item');

console.log("Heading element:", heading);
console.log("Text items (NodeList):");
textItems.forEach((item, index) => console.log(`Item ${index + 1}:`, item));

// 2. Changing Content
heading.textContent = "DOM Manipulation in Action!";
textItems[0].innerHTML = "<em>Content changed by JavaScript!</em>";

// 3. Modifying Attributes and Styles
heading.style.color = "#007bff";
textItems[1].classList.add('highlight');

// 4. Creating and Appending Elements
let elementCount = 0;
addElementBtn.addEventListener('click', () => {
    elementCount++;
    const newParagraph = document.createElement('p');
    newParagraph.textContent = `Dynamically added element ${elementCount}`;
    newParagraph.classList.add('text-item');
    container.appendChild(newParagraph);
    console.log(`Added element: Dynamically added element ${elementCount}`);
});

// 5. Removing Elements
removeElementBtn.addEventListener('click', () => {
    const lastChild = container.lastElementChild;
    if (lastChild && lastChild.classList.contains('text-item')) {
        container.removeChild(lastChild);
        console.log("Removed last dynamically added element.");
    } else {
        console.log("No more dynamic elements to remove.");
    }
});

console.log("DOM Manipulation script loaded.");