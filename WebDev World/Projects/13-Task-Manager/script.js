document.addEventListener('DOMContentLoaded', () => {
    const taskTitleInput = document.getElementById('taskTitleInput');
    const taskDueDateInput = document.getElementById('taskDueDateInput');
    const taskPriorityInput = document.getElementById('taskPriorityInput');
    const addTaskBtn = document.getElementById('addTaskBtn');
    const filterPriority = document.getElementById('filterPriority');
    const taskList = document.getElementById('taskList');

    let tasks = JSON.parse(localStorage.getItem('tasks')) || [];

    function saveTasks() {
        localStorage.setItem('tasks', JSON.stringify(tasks));
    }

    function renderTasks() {
        taskList.innerHTML = '';
        const currentFilter = filterPriority.value;

        const filteredTasks = tasks.filter(task => {
            if (currentFilter === 'all') {
                return true;
            }
            return task.priority === currentFilter;
        });

        filteredTasks.forEach((task, index) => {
            const listItem = document.createElement('li');
            listItem.innerHTML = `
                <div class="task-details">
                    <span class="task-title">${task.title}</span>
                    <span class="task-meta">Due: ${task.dueDate} | Priority: ${task.priority}</span>
                </div>
                <div class="task-actions">
                    <button class="complete-btn" data-index="${index}">${task.completed ? 'Undo' : 'Complete'}</button>
                    <button class="delete-btn" data-index="${index}">Delete</button>
                </div>
            `;
            if (task.completed) {
                listItem.classList.add('completed');
            }
            taskList.appendChild(listItem);
        });
    }

    addTaskBtn.addEventListener('click', () => {
        const title = taskTitleInput.value.trim();
        const dueDate = taskDueDateInput.value;
        const priority = taskPriorityInput.value;

        if (title && dueDate) {
            tasks.push({ title, dueDate, priority, completed: false });
            taskTitleInput.value = '';
            taskDueDateInput.value = '';
            taskPriorityInput.value = 'low';
            saveTasks();
            renderTasks();
        } else {
            alert('Please enter a task title and due date.');
        }
    });

    taskList.addEventListener('click', (e) => {
        if (e.target.classList.contains('delete-btn')) {
            const index = parseInt(e.target.dataset.index);
            if (confirm('Are you sure you want to delete this task?')) {
                tasks.splice(index, 1);
                saveTasks();
                renderTasks();
            }
        } else if (e.target.classList.contains('complete-btn')) {
            const index = parseInt(e.target.dataset.index);
            tasks[index].completed = !tasks[index].completed;
            saveTasks();
            renderTasks();
        }
    });

    filterPriority.addEventListener('change', renderTasks);

    renderTasks();
});