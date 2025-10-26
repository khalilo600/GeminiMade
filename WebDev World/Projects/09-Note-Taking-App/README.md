# 09 - Note-Taking App

**Technologies:** HTML, CSS, JavaScript (Local Storage)

This project involves building a simple client-side note-taking application. It will allow you to practice DOM manipulation, event handling, and persistent data storage using the browser's Local Storage API.

## Project Goal:

Develop a web-based note-taking app where users can create, view, edit, and delete notes, with notes persisting even after the browser is closed.

## Key Features to Implement:

*   **Add New Note:** An input field (e.g., `textarea`) and a button to create a new note.
*   **Display Notes:** Show a list of all saved notes.
*   **Edit Note:** Allow users to modify the content of an existing note.
*   **Delete Note:** Provide a way to remove notes.
*   **Persistent Storage:** Use `localStorage` to save notes so they are available when the user revisits the app.
*   **Responsive Design:** Ensure the app is usable and looks good on various screen sizes.
*   **Basic Styling:** A clean and intuitive user interface.

## Learning Objectives:

Upon completing this project, you should be able to:

*   Structure a dynamic list of items using HTML and CSS.
*   Utilize JavaScript for creating, reading, updating, and deleting (CRUD) data in the DOM.
*   Implement event listeners for user interactions (add, edit, delete).
*   Understand and apply the Web Storage API (`localStorage`) for client-side data persistence.
*   Manage application state effectively.

## Getting Started:

1.  **HTML Structure:** Create an input area for new notes, a container for displaying existing notes, and buttons for actions.
2.  **CSS Styling:** Style the notes, input area, and buttons for a clean and functional look.
3.  **JavaScript Logic:**
    *   **Load Notes:** On app startup, check `localStorage` for existing notes and display them.
    *   **Add Note:** Get input value, create a new note object, add to an array, save to `localStorage`, and update the DOM.
    *   **Edit Note:** Implement a mechanism to allow users to edit note content (e.g., double-click to make editable, save on blur).
    *   **Delete Note:** Remove the note from the array, update `localStorage`, and remove from the DOM.
    *   **Save to Local Storage:** Create a helper function to save the current array of notes to `localStorage` whenever it changes.

## Deliverables:

*   `index.html`
*   `style.css`
*   `script.js`

---

This project is excellent for practicing full CRUD operations on the client-side and understanding how to make web applications remember user data. Good luck!