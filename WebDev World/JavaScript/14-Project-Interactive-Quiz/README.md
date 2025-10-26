# 14 - Project: Interactive Quiz

In this project, you will build a simple interactive quiz application using HTML, CSS, and JavaScript. This project will help you practice DOM manipulation, event handling, and basic logic to create a dynamic user experience.

## Project Brief

Create a web-based quiz application that:

*   Displays a series of multiple-choice questions.
*   Allows the user to select an answer.
*   Provides immediate feedback (correct/incorrect).
*   Keeps track of the score.
*   Displays the final score at the end of the quiz.

## Files to Create/Modify

*   `index.html`: The main HTML structure for the quiz.
*   `style.css`: Styles for the quiz layout and appearance.
*   `script.js`: JavaScript logic for questions, answers, scoring, and DOM manipulation.

## How to Approach This Project

1.  **HTML Structure (`index.html`):**
    *   Create a container for the quiz.
    *   Elements to display the question, answer choices (e.g., buttons or radio inputs), a submit/next button, and a score display.
    *   Initially, you might hide the score display.

2.  **Basic Styling (`style.css`):**
    *   Style the quiz container, question text, and answer buttons.
    *   Add styles for correct/incorrect feedback.

3.  **JavaScript Logic (`script.js`):**
    *   **Data Structure:** Define your quiz questions and answers in a JavaScript array of objects.
    *   **DOM Elements:** Get references to the HTML elements you'll need to manipulate (question display, answer buttons, score, etc.).
    *   **State Variables:** Keep track of the current question index and the user's score.
    *   **`loadQuestion()` function:** Displays the current question and its answer choices.
    *   **`checkAnswer()` function:** Checks if the selected answer is correct, updates the score, and provides feedback.
    *   **`nextQuestion()` function:** Moves to the next question or ends the quiz.
    *   **Event Listeners:** Attach event listeners to answer buttons and the next/submit button.
    *   **`displayResult()` function:** Shows the final score and perhaps a restart button.

## Example JavaScript Data Structure (Conceptual):

```javascript
const quizData = [
  {
    question: "What is the capital of France?",
    answers: [
      { text: "Berlin", correct: false },
      { text: "Paris", correct: true },
      { text: "Rome", correct: false },
      { text: "Madrid", correct: false }
    ]
  },
  {
    question: "Which planet is known as the Red Planet?",
    answers: [
      { text: "Earth", correct: false },
      { text: "Mars", correct: true },
      { text: "Jupiter", correct: false },
      { text: "Venus", correct: false }
    ]
  }
  // More questions...
];
```

## Further Exploration (Optional):

- Add a timer for each question or the entire quiz.
- Implement a progress bar.
- Store high scores using local storage.
- Add different types of questions (e.g., true/false, fill-in-the-blank).

---

This project is an excellent way to practice integrating HTML, CSS, and JavaScript to build a functional and interactive web application. Next, we will build a weather application.