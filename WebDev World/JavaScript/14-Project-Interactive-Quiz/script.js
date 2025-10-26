// script.js for 14-Project-Interactive-Quiz

document.addEventListener('DOMContentLoaded', () => {
    // --- Quiz Data ---
    const quizData = [
        {
            question: "What does HTML stand for?",
            answers: [
                { text: "HyperText Markup Language", correct: true },
                { text: "High-level Text Management Language", correct: false },
                { text: "Hyper Transferring Markup Language", correct: false },
                { text: "Home Tool Markup Language", correct: false }
            ]
        },
        {
            question: "Which CSS property is used to change the background color?",
            answers: [
                { text: "color", correct: false },
                { text: "background-color", correct: true },
                { text: "bgcolor", correct: false },
                { text: "bg-color", correct: false }
            ]
        },
        {
            question: "Which JavaScript keyword declares a variable with block scope?",
            answers: [
                { text: "var", correct: false },
                { text: "const", correct: true },
                { text: "let", correct: true },
                { text: "Both b and c", correct: true } // Corrected answer from just const to both b and c as let also has block scope
            ]
        },
        {
            question: "What is the result of `10 + \"5\"` in JavaScript?",
            answers: [
                { text: "15", correct: false },
                { text: "\"105\"", correct: true },
                { text: "Error", correct: false },
                { text: "Undefined", correct: false }
            ]
        },
        {
            question: "Which of the following is NOT a JavaScript data type?",
            answers: [
                { text: "Boolean", correct: false },
                { text: "Float", correct: true },
                { text: "Symbol", correct: false },
                { text: "BigInt", correct: false }
            ]
        }
    ];

    // --- DOM Elements ---
    const questionContainerElement = document.getElementById('question-container');
    const questionElement = document.getElementById('question');
    const answerButtonsElement = document.getElementById('answer-buttons');
    const nextButton = document.getElementById('next-btn');
    const restartButton = document.getElementById('restart-btn');
    const resultContainer = document.getElementById('result-container');
    const scoreDisplay = document.getElementById('score-display');
    const totalQuestionsDisplay = document.getElementById('total-questions');
    const feedbackSummary = document.getElementById('feedback-summary');

    // --- State Variables ---
    let currentQuestionIndex = 0;
    let score = 0;
    let quizFeedback = []; // To store feedback for each question

    // --- Functions ---

    /**
     * Starts the quiz, initializes state, and displays the first question.
     */
    function startQuiz() {
        currentQuestionIndex = 0;
        score = 0;
        quizFeedback = [];
        resultContainer.classList.add('hide');
        questionContainerElement.classList.remove('hide');
        nextButton.classList.remove('hide');
        restartButton.classList.add('hide'); // Hide restart button initially
        setNextQuestion();
    }

    /**
     * Sets up and displays the next question or shows the final results.
     */
    function setNextQuestion() {
        resetState();
        if (currentQuestionIndex < quizData.length) {
            showQuestion(quizData[currentQuestionIndex]);
        } else {
            showResult();
        }
    }

    /**
     * Displays a given question object on the page.
     * @param {object} question - The question object to display.
     */
    function showQuestion(question) {
        questionElement.innerText = question.question;
        question.answers.forEach(answer => {
            const button = document.createElement('button');
            button.innerText = answer.text;
            button.classList.add('btn');
            if (answer.correct) {
                button.dataset.correct = answer.correct; // Store correctness in dataset
            }
            button.addEventListener('click', selectAnswer);
            answerButtonsElement.appendChild(button);
        });
    }

    /**
     * Resets the UI components for the next question.
     */
    function resetState() {
        clearStatusClass(document.body);
        nextButton.classList.add('hide');
        while (answerButtonsElement.firstChild) {
            answerButtonsElement.removeChild(answerButtonsElement.firstChild);
        }
    }

    /**
     * Handles the user's answer selection.
     * @param {Event} e - The click event object.
     */
    function selectAnswer(e) {
        const selectedButton = e.target;
        const correct = selectedButton.dataset.correct === 'true';

        // Store feedback for this question
        quizFeedback.push({
            question: quizData[currentQuestionIndex].question,
            selectedAnswer: selectedButton.innerText,
            correctAnswer: quizData[currentQuestionIndex].answers.find(ans => ans.correct).text,
            isCorrect: correct
        });

        if (correct) {
            score++;
        }
        setStatusClass(document.body, correct);
        Array.from(answerButtonsElement.children).forEach(button => {
            setStatusClass(button, button.dataset.correct === 'true');
            button.removeEventListener('click', selectAnswer); // Disable further clicks
            button.disabled = true; // Disable all answer buttons
        });
        if (currentQuestionIndex < quizData.length) {
            nextButton.classList.remove('hide');
        } else {
            nextButton.classList.add('hide');
        }
    }

    /**
     * Applies a class to an element based on correctness.
     * @param {HTMLElement} element - The element to apply the class to.
     * @param {boolean} correct - Whether the answer was correct.
     */
    function setStatusClass(element, correct) {
        clearStatusClass(element);
        if (correct) {
            element.classList.add('correct');
        } else {
            element.classList.add('incorrect');
        }
    }

    /**
     * Removes correct/incorrect status classes from an element.
     * @param {HTMLElement} element - The element to clear classes from.
     */
    function clearStatusClass(element) {
        element.classList.remove('correct');
        element.classList.remove('incorrect');
    }

    /**
     * Displays the final quiz results and feedback summary.
     */
    function showResult() {
        questionContainerElement.classList.add('hide');
        nextButton.classList.add('hide');
        resultContainer.classList.remove('hide');
        restartButton.classList.remove('hide'); // Show restart button now

        scoreDisplay.innerText = score;
        totalQuestionsDisplay.innerText = quizData.length;

        feedbackSummary.innerHTML = '';
        quizFeedback.forEach((feedbackItem, index) => {
            const feedbackDiv = document.createElement('p');
            feedbackDiv.classList.add('feedback-item');
            feedbackDiv.classList.add(feedbackItem.isCorrect ? 'correct-feedback' : 'incorrect-feedback');
            feedbackDiv.innerHTML = '
                <strong>Q' + (index + 1) + ': ' + feedbackItem.question + '</strong><br>
                Your Answer: ' + (feedbackItem.selectedAnswer || 'Not answered') + '<br>
                Correct Answer: <span class="correct-answer">' + feedbackItem.correctAnswer + '</span>
            ';
            feedbackSummary.appendChild(feedbackDiv);
        });
    }

    // --- Event Listeners ---
    nextButton.addEventListener('click', () => {
        currentQuestionIndex++;
        setNextQuestion();
    });
    restartButton.addEventListener('click', startQuiz);

    // Initial call to start the quiz
    startQuiz();
});