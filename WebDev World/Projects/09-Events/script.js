const myButton = document.getElementById('myButton');
const messageParagraph = document.getElementById('message');
const hoverDiv = document.getElementById('hoverDiv');
const myInput = document.getElementById('myInput');
const inputDisplay = document.getElementById('inputDisplay');
const myLink = document.getElementById('myLink');

// Click Event
myButton.addEventListener('click', () => {
    messageParagraph.textContent = "Button was clicked!";
    console.log("Button Clicked!");
});

// Mouseover and Mouseout Events
hoverDiv.addEventListener('mouseover', () => {
    hoverDiv.classList.add('hovered');
    console.log("Mouse entered hoverDiv");
});

hoverDiv.addEventListener('mouseout', () => {
    hoverDiv.classList.remove('hovered');
    console.log("Mouse left hoverDiv");
});

// Input Event (for real-time input changes)
myInput.addEventListener('input', (event) => {
    inputDisplay.textContent = `You typed: ${event.target.value}`;
    console.log("Input value changed:", event.target.value);
});

// Keydown Event (for keyboard presses)
document.addEventListener('keydown', (event) => {
    console.log(`Key pressed: ${event.key} (KeyCode: ${event.keyCode})`);
    if (event.key === 'Enter') {
        console.log("Enter key was pressed!");
    }
});

// Prevent Default Behavior
myLink.addEventListener('click', (event) => {
    event.preventDefault(); // Prevents the default action of the link (navigating to Google)
    console.log("Link click prevented. You would have gone to Google!");
    alert("Navigation to Google prevented!");
});

console.log("Event handling script loaded.");