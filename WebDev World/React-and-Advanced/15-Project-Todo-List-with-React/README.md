# 15 - Project: Todo List with React

**Technologies:** React (Hooks: `useState`, `useEffect`), HTML, CSS (Optional: Local Storage)

This project involves building a classic Todo List application using React. It's an excellent way to solidify your understanding of React fundamentals, including component state, props, event handling, and conditional rendering. Optionally, you can add data persistence using `localStorage`.

## Project Goal:

Develop a functional and interactive Todo List application using React that allows users to add, mark as complete, edit, and delete tasks.

## Key Features to Implement:

*   **Add New Todo:** An input field and a button to add new tasks to the list.
*   **Display Todos:** Show a list of all tasks, clearly indicating their completion status.
*   **Mark as Complete:** A checkbox or button next to each todo item to toggle its completion status.
*   **Edit Todo:** Allow users to modify the text of an existing todo item.
*   **Delete Todo:** A button next to each todo item to remove it from the list.
*   **Filter Todos (Optional):** Buttons to filter tasks (e.g., "All", "Active", "Completed").
*   **Persistent Storage (Optional):** Use `localStorage` to save todos so they are not lost when the browser is closed.
*   **Responsive Design:** Ensure the app is usable and looks good on various screen sizes.

## Learning Objectives:

Upon completing this project, you should be able to:

*   Manage component state effectively using the `useState` Hook.
*   Pass data and functions between parent and child components using `props`.
*   Handle user input and events in React.
*   Render lists of items dynamically and correctly use `keys`.
*   Implement conditional rendering for UI elements (e.g., showing different styles for completed tasks).
*   (Optional) Use `useEffect` for side effects like `localStorage` interaction.

## Getting Started:

1.  **Setup React Project:** If you haven't already, create a new React project using `npx create-react-app todo-app`.
2.  **Component Structure:** Plan your components. You'll likely need:
    *   `App.js` (main component, manages overall state)
    *   `TodoForm.js` (for adding new todos)
    *   `TodoList.js` (for displaying the list of todos)
    *   `TodoItem.js` (for individual todo items)
3.  **State Management:** In `App.js`, use `useState` to manage an array of todo objects (e.g., `[{ id: 1, text: 'Learn React', completed: false }]`).
4.  **Pass Props:** Pass the `todos` array and functions to modify it down to child components.
5.  **Event Handling:** Implement event handlers for adding, toggling, editing, and deleting todos.
6.  **Render Lists:** Use `map()` to render the `TodoItem` components within `TodoList`, ensuring each `TodoItem` has a unique `key`.
7.  **Styling:** Apply CSS to make your todo list visually appealing.
8.  **Persistence (Optional):** Use `useEffect` to save and load todos from `localStorage`.

## Deliverables:

*   `src/App.js`
*   `src/components/TodoForm.js`
*   `src/components/TodoList.js`
*   `src/components/TodoItem.js`
*   `src/index.css` or `src/App.css`

---

This project is a cornerstone for understanding how to build interactive applications with React. Good luck!