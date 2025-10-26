# 28-Expense-Tracker-App

## Description

A full-stack Expense Tracker application built with Node.js (Express) for the backend and SQLite for data persistence, along with HTML, CSS, and JavaScript for the frontend. Users can add, view, and delete expenses.

## Features

*   Add new expenses with a description, amount, and date.
*   View a list of all recorded expenses.
*   Delete existing expenses.
*   Data is persisted in a SQLite database.

## Technologies Used

*   **Frontend:** HTML5, CSS3, JavaScript
*   **Backend:** Node.js, Express.js
*   **Database:** SQLite3

## How to Run

1.  **Navigate to the project directory:**
    ```bash
    cd /home/nk/Documents/gemini_Oct/WebDev World/Projects/28-Expense-Tracker-App
    ```

2.  **Install dependencies:**
    ```bash
    npm install
    ```

3.  **Start the backend server:**
    ```bash
    node server.js
    ```
    The server will start on `http://localhost:3000` (or another port if `PORT` environment variable is set).

4.  **Open the application:**
    *   Open your web browser and go to `http://localhost:3000`.

## API Endpoints

*   `GET /api/expenses`: Get all expenses.
*   `POST /api/expenses`: Add a new expense. Requires `description`, `amount`, and `date` in the request body.
*   `DELETE /api/expenses/:id`: Delete an expense by its ID.
