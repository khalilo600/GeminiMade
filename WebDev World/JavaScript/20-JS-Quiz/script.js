// script.js for 20-JS-Quiz

document.addEventListener('DOMContentLoaded', () => {
    const questions = [
        {
            question: "Which keyword is used to declare a variable in JavaScript that cannot be reassigned?",
            options: ["var", "let", "const", "static"],
            answer: "const"
        },
        {
            question: "Which operator is used for strict equality (checks both value and type)?",
            options: ["==", "=", "===", "!="],
            answer: "==="
        },
        {
            question: "What is the correct way to write an `if` statement in JavaScript?",
            options: ["if i == 5 then", "if (i == 5)", "if i = 5", "if i = 5 then"],
            answer: "if (i == 5)"
        },
        {
            question: "How do you create a function in JavaScript?",
            options: ["function myFunction()", "function:myFunction()", "function = myFunction()", "myFunction function()"],
            answer: "function myFunction()"
        },
        {
            question: "How do you call a function named \"myFunction\"?",
            options: ["call myFunction()", "myFunction()", "call function myFunction()", "run myFunction()"],
            answer: "myFunction()"
        },
        {
            question: "How do you write an array in JavaScript?",
            options: ["var colors = \"red\", \"green\", \"blue\"", "var colors = (1:\"red\", 2:\"green\", 3:\"blue\")", "var colors = [\"red\", \"green\", \"blue\"]", "var colors = {\"red\", \"green\", \"blue\"}"],
            answer: "var colors = [\"red\", \"green\", \"blue\"]"
        },
        {
            question: "Which event occurs when the user clicks on an HTML element?",
            options: ["onchange", "onclick", "onmouseover", "onmouseclick"],
            answer: "onclick"
        },
        {
            question: "How do you get the HTML element with id=\"demo\"?",
            options: ["document.getElement(\"demo\")", "document.getElementById(\"demo\")", "document.querySelector(\"#demo\")", "Both b and c"],
            answer: "Both b and c"
        },
        {
            question: "Which of these is NOT a JavaScript data type?",
            options: ["Boolean", "String", "Float", "Undefined"],
            answer: "Float"
        },
        {
            question: "What is the purpose of the `setTimeout` function?",
            options: ["To pause the execution of the script for a specified time.", "To execute a function repeatedly after a specified time interval.", "To execute a function once after a specified delay.", "To set a timer for the entire script."],
            answer: "To execute a function once after a specified delay."
        }
    ];

    const questionsList = document.getElementById('questions-list');
    const submitQuizBtn = document.getElementById('submitQuizBtn');
    const resultsContainer = document.getElementById('results-container');
    const scoreDisplay = document.getElementById('score');
    const feedbackDisplay = document.getElementById('feedback');
    const retakeQuizBtn = document.getElementById('retakeQuizBtn');

    function renderQuiz() {
        questionsList.innerHTML = '';
        questions.forEach((q, index) => {
            const questionDiv = document.createElement('div');
            questionDiv.classList.add('question');
            questionDiv.innerHTML = `
                <p>${index + 1}. ${q.question}</p>
                <div class="options">
                    ${q.options.map(option => `
                        <label>
                            <input type="radio" name="question${index}" value="${option}">
                            ${option}
                        </label>
                    `).join('')}
                </div>
            `;
            questionsList.appendChild(questionDiv);
        });
        resultsContainer.style.display = 'none';
        submitQuizBtn.style.display = 'block';
    }

    function submitQuiz() {
        let score = 0;
        let feedbackHtml = '';

        questions.forEach((q, index) => {
            const selectedOption = document.querySelector(`input[name="question${index}"]:checked`);
            const questionDiv = questionsList.children[index];

            let isCorrect = false;
            if (selectedOption) {
                if (selectedOption.value === q.answer) {
                    score++;
                    isCorrect = true;
                }
            }

            feedbackHtml += `
                <div class="feedback-item ${isCorrect ? 'correct' : 'incorrect'}">
                    <p><strong>${index + 1}. ${q.question}</strong></p>
                    <p>Your Answer: ${selectedOption ? selectedOption.value : 'No answer'}</p>
                    <p class="correct-answer">Correct Answer: ${q.answer}</p>
                </div>
            `;
        });

        scoreDisplay.textContent = `You scored ${score} out of ${questions.length}!`;
        feedbackDisplay.innerHTML = feedbackHtml;

        resultsContainer.style.display = 'block';
        submitQuizBtn.style.display = 'none';
    }

    submitQuizBtn.addEventListener('click', submitQuiz);
    retakeQuizBtn.addEventListener('click', renderQuiz);

    // Initial render
    renderQuiz();
});
