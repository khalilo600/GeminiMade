// script.js for 12-Error-Handling

document.addEventListener('DOMContentLoaded', () => {
    const tryCatchDemoBtn = document.getElementById('tryCatchDemoBtn');
    const tryCatchOutput = document.getElementById('tryCatchOutput');
    const throwDemoBtn = document.getElementById('throwDemoBtn');
    const ageInput = document.getElementById('ageInput');
    const throwOutput = document.getElementById('throwOutput');

    // --- try...catch...finally Demo ---
    function divide(a, b) {
        tryCatchOutput.innerHTML += `<p>Attempting division: ${a} / ${b}</p>`;
        try {
            if (b === 0) {
                throw new Error("Division by zero is not allowed.");
            }
            const result = a / b;
            tryCatchOutput.innerHTML += `<p>Result: ${result}</p>`;
            return result;
        } catch (error) {
            tryCatchOutput.innerHTML += `<p style="color: red;">Caught Error: ${error.message}</p>`;
            console.error("An error occurred: " + error.message);
            return null;
        } finally {
            tryCatchOutput.innerHTML += `<p>Division attempt finished.</p><hr>`;
            console.log("Division attempt finished.");
        }
    }

    if (tryCatchDemoBtn) {
        tryCatchDemoBtn.addEventListener('click', () => {
            tryCatchOutput.innerHTML = '<h4>Try...Catch...Finally Demo:</h4>';
            divide(10, 2);
            divide(10, 0);
            divide(15, 3);
        });
    }

    // --- throw Statement Demo ---
    function validateAge(age) {
        if (age < 0 || age > 120) {
            throw new RangeError("Age must be between 0 and 120.");
        }
        throwOutput.innerHTML += `<p style="color: green;">Age ${age} is valid.</p>`;
        console.log("Age is valid.");
    }

    if (throwDemoBtn && ageInput) {
        throwDemoBtn.addEventListener('click', () => {
            throwOutput.innerHTML = '<h4>Throw Statement Demo:</h4>';
            const age = parseInt(ageInput.value);

            try {
                validateAge(age);
            } catch (error) {
                if (error instanceof RangeError) {
                    throwOutput.innerHTML += `<p style="color: red;">Validation Error: ${error.message}</p>`;
                    console.error("Validation Error: " + error.message);
                } else {
                    throwOutput.innerHTML += `<p style="color: red;">Unknown Error: ${error.message}</p>`;
                    console.error("Unknown Error: " + error.message);
                }
            }
        });
    }
});