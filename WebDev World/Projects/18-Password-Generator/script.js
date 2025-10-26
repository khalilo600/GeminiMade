document.addEventListener('DOMContentLoaded', () => {
    const passwordDisplay = document.getElementById('passwordDisplay');
    const copyButton = document.getElementById('copyButton');
    const lengthInput = document.getElementById('length');
    const uppercaseCheckbox = document.getElementById('uppercase');
    const lowercaseCheckbox = document.getElementById('lowercase');
    const numbersCheckbox = document.getElementById('numbers');
    const symbolsCheckbox = document.getElementById('symbols');
    const generateButton = document.getElementById('generateButton');

    const uppercaseChars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
    const lowercaseChars = 'abcdefghijklmnopqrstuvwxyz';
    const numberChars = '0123456789';
    const symbolChars = '!@#$%^&*()_+-=[]{}|;:,.<>?';

    function generatePassword() {
        const length = lengthInput.value;
        let characters = '';
        let password = '';

        if (uppercaseCheckbox.checked) characters += uppercaseChars;
        if (lowercaseCheckbox.checked) characters += lowercaseChars;
        if (numbersCheckbox.checked) characters += numberChars;
        if (symbolsCheckbox.checked) characters += symbolChars;

        if (characters === '') {
            alert("Please select at least one character type.");
            return '';
        }

        for (let i = 0; i < length; i++) {
            const randomIndex = Math.floor(Math.random() * characters.length);
            password += characters[randomIndex];
        }
        return password;
    }

    generateButton.addEventListener('click', () => {
        passwordDisplay.value = generatePassword();
    });

    copyButton.addEventListener('click', () => {
        if (passwordDisplay.value) {
            navigator.clipboard.writeText(passwordDisplay.value)
                .then(() => {
                    alert("Password copied to clipboard!");
                })
                .catch(err => {
                    console.error('Failed to copy password:', err);
                    alert("Failed to copy password.");
                });
        } else {
            alert("No password to copy.");
        }
    });

    // Initial password generation
    passwordDisplay.value = generatePassword();

    console.log("Password Generator loaded!");
});