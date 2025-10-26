const taskInput = document.getElementById('task-input');
const addTaskBtn = document.getElementById('add-task-btn');
const taskList = document.getElementById('task-list');

document.addEventListener('DOMContentLoaded', loadTasks);
addTaskBtn.addEventListener('click', addTask);
taskList.addEventListener('click', handleTaskClick);

function addTask() {
    const taskText = taskInput.value.trim();
    if (taskText !== '') {
        createTaskItem(taskText);
        taskInput.value = '';
        saveTasks();
    }
}

function createTaskItem(taskText, isCompleted = false) {
    const taskItem = document.createElement('li');
    taskItem.className = 'task-item';
    if (isCompleted) {
        taskItem.classList.add('completed');
    }
    taskItem.innerHTML = `
        <input type="checkbox" ${isCompleted ? 'checked' : ''}>
        <span>${taskText}</span>
        <button class="delete-btn">Delete</button>
    `;
    taskList.appendChild(taskItem);
}

function handleTaskClick(event) {
    const target = event.target;
    if (target.tagName === 'INPUT' && target.type === 'checkbox') {
        target.parentElement.classList.toggle('completed');
        saveTasks();
    } else if (target.classList.contains('delete-btn')) {
        target.parentElement.remove();
        saveTasks();
    } else if (target.tagName === 'SPAN') {
        editTask(target);
    }
}

function editTask(spanElement) {
    const taskItem = spanElement.parentElement;
    const currentText = spanElement.textContent;
    const inputElement = document.createElement('input');
    inputElement.type = 'text';
    inputElement.value = currentText;
    taskItem.insertBefore(inputElement, spanElement);
    taskItem.removeChild(spanElement);
    inputElement.focus();

    function updateTask() {
        const newText = inputElement.value.trim();
        if (newText) {
            const newSpanElement = document.createElement('span');
            newSpanElement.textContent = newText;
            taskItem.insertBefore(newSpanElement, inputElement);
            taskItem.removeChild(inputElement);
            saveTasks();
        } else {
            taskItem.remove();
            saveTasks();
        }
    }

    inputElement.addEventListener('blur', updateTask);
    inputElement.addEventListener('keydown', (event) => {
        if (event.key === 'Enter') {
            updateTask();
        }
    });
}

function saveTasks() {
    const tasks = [];
    taskList.querySelectorAll('.task-item').forEach(taskItem => {
        const span = taskItem.querySelector('span');
        if (span) {
            tasks.push({
                text: span.textContent,
                completed: taskItem.classList.contains('completed')
            });
        }
    });
    localStorage.setItem('tasks', JSON.stringify(tasks));
}

function loadTasks() {
    const tasks = JSON.parse(localStorage.getItem('tasks'));
    if (tasks) {
        tasks.forEach(task => {
            createTaskItem(task.text, task.completed);
        });
    }
}
