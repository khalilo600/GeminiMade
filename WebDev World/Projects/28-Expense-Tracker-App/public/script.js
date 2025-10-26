document.addEventListener('DOMContentLoaded', () => {
    const descriptionInput = document.getElementById('descriptionInput');
    const amountInput = document.getElementById('amountInput');
    const dateInput = document.getElementById('dateInput');
    const addExpenseBtn = document.getElementById('addExpenseBtn');
    const expensesList = document.getElementById('expensesList');

    // Set today's date as default for the date input
    const today = new Date();
    const year = today.getFullYear();
    const month = String(today.getMonth() + 1).padStart(2, '0'); // January is 0!
    const day = String(today.getDate()).padStart(2, '0');
    dateInput.value = `${year}-${month}-${day}`;

    async function fetchExpenses() {
        const response = await fetch('/api/expenses');
        const data = await response.json();
        if (data.message === 'success') {
            renderExpenses(data.data);
        }
    }

    async function addExpense(description, amount, date) {
        const response = await fetch('/api/expenses', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ description, amount: parseFloat(amount), date }),
        });
        const data = await response.json();
        if (data.message === 'success') {
            descriptionInput.value = '';
            amountInput.value = '';
            fetchExpenses();
        } else {
            alert('Error adding expense: ' + data.error);
        }
    }

    async function deleteExpense(id) {
        const response = await fetch(`/api/expenses/${id}`, {
            method: 'DELETE',
        });
        const data = await response.json();
        if (data.message === 'deleted') {
            fetchExpenses();
        } else {
            alert('Error deleting expense: ' + data.error);
        }
    }

    function renderExpenses(expenses) {
        expensesList.innerHTML = '';
        expenses.forEach(expense => {
            const listItem = document.createElement('li');
            listItem.innerHTML = `
                <span>${expense.description}</span>
                <span class="expense-amount">$${expense.amount.toFixed(2)}</span>
                <span class="expense-date">${expense.date}</span>
                <button data-id="${expense.id}">Delete</button>
            `;
            expensesList.appendChild(listItem);
        });
    }

    addExpenseBtn.addEventListener('click', () => {
        const description = descriptionInput.value.trim();
        const amount = amountInput.value.trim();
        const date = dateInput.value;

        if (description && amount && date) {
            addExpense(description, amount, date);
        } else {
            alert('Please fill in all fields.');
        }
    });

    expensesList.addEventListener('click', (e) => {
        if (e.target.tagName === 'BUTTON') {
            const id = e.target.dataset.id;
            if (confirm('Are you sure you want to delete this expense?')) {
                deleteExpense(id);
            }
        }
    });

    fetchExpenses();
});