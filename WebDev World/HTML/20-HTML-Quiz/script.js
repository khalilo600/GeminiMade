document.addEventListener('DOMContentLoaded', () => {
    const questions = [
        {
            question: "What does HTML stand for?",
            answers: [
                { text: "HyperText Markup Language", correct: true },
                { text: "Hyperlinks and Text Markup Language", correct: false },
                { text: "Home Tool Markup Language", correct: false },
                { text: "HyperTool Multi Language", correct: false }
            ]
        },
        {
            question: "Which HTML tag is used to define an internal style sheet?",
            answers: [
                { text: "<script>", correct: false },
                { text: "<css>", correct: false },
                { text: "<style>", correct: true },
                { text: "<link>", correct: false }
            ]
        },
        {
            question: "Which HTML element is used for specifying a footer for a document or section?",
            answers: [
                { text: "<bottom>", correct: false },
                { text: "<footer>", correct: true },
                { text: "<section>", correct: false },
                { text: "<aside>", correct: false }
            ]
        },
        {
            question: "What is the correct HTML element for inserting a line break?",
            answers: [
                { text: "<lb>", correct: false },
                { text: "<break>", correct: false },
                { text: "<br>", correct: true },
                { text: "<newline>", correct: false }
            ]
        }
    ];

    const questionElement = document.getElementById('question');
    const answerButtonsElement = document.getElementById('answer-buttons');
    const nextButton = document.getElementById('next-btn');
    const quizContainer = document.getElementById('quiz');
    const resultContainer = document.getElementById('result');
    const scoreElement = document.getElementById('score');
    const totalQuestionsElement = document.getElementById('total-questions');
    const restartButton = document.getElementById('restart-btn');

    let currentQuestionIndex = 0;
    let score = 0;

    function startQuiz() {
        currentQuestionIndex = 0;
        score = 0;
        quizContainer.classList.remove('hide');
        resultContainer.classList.add('hide');
        nextButton.textContent = 'Next';
        showQuestion();
    }

    function showQuestion() {
        resetState();
        const currentQuestion = questions[currentQuestionIndex];
        questionElement.textContent = currentQuestion.question;

        currentQuestion.answers.forEach(answer => {
            const button = document.createElement('button');
            button.textContent = answer.text;
            button.classList.add('btn');
            if (answer.correct) {
                button.dataset.correct = answer.correct;
            }
            button.addEventListener('click', selectAnswer);
            answerButtonsElement.appendChild(button);
        });
    }

    function resetState() {
        nextButton.classList.add('hide');
        while (answerButtonsElement.firstChild) {
            answerButtonsElement.removeChild(answerButtonsElement.firstChild);
        }
    }

    function selectAnswer(e) {
        const selectedButton = e.target;
        const isCorrect = selectedButton.dataset.correct === 'true';
        if (isCorrect) {
            score++;
        }
        Array.from(answerButtonsElement.children).forEach(button => {
            setStatusClass(button, button.dataset.correct === 'true');
        });
        nextButton.classList.remove('hide');
    }

    function setStatusClass(element, correct) {
        clearStatusClass(element);
        if (correct) {
            element.classList.add('correct');
        } else {
            element.classList.add('incorrect');
        }
    }

    function clearStatusClass(element) {
        element.classList.remove('correct');
        element.classList.remove('incorrect');
    }

    nextButton.addEventListener('click', () => {
        currentQuestionIndex++;
        if (currentQuestionIndex < questions.length) {
            showQuestion();
        } else {
            showResult();
        }
    });

    function showResult() {
        quizContainer.classList.add('hide');
        resultContainer.classList.remove('hide');
        scoreElement.textContent = score;
        totalQuestionsElement.textContent = questions.length;
    }

    restartButton.addEventListener('click', startQuiz);

    startQuiz();
});