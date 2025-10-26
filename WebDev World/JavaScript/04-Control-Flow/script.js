// script.js for 04-Control-Flow

document.addEventListener('DOMContentLoaded', () => {
    const demonstrateButton = document.getElementById('demonstrateButton');
    const outputDiv = document.getElementById('output');

    if (demonstrateButton && outputDiv) {
        demonstrateButton.addEventListener('click', () => {
            let outputContent = '<h3>Demonstration Output:</h3>';

            // Conditional Statements
            outputContent += '<h4>Conditional Statements:</h4>';
            let temperature = 25;
            outputContent += `<p>Temperature: ${temperature}°C</p>`;
            if (temperature > 30) {
                outputContent += '<p>It's hot!</p>';
            } else if (temperature > 20) {
                outputContent += '<p>It's warm.</p>';
            } else {
                outputContent += '<p>It's cool.</p>';
            }

            let day = "Wednesday";
            outputContent += `<p>Day: ${day}</p>`;
            switch (day) {
                case "Monday":
                    outputContent += '<p>Start of the week.</p>';
                    break;
                case "Friday":
                    outputContent += '<p>End of the week!</p>';
                    break;
                default:
                    outputContent += '<p>Mid-week.</p>';
            }

            // Loop Statements
            outputContent += '<h4>Loop Statements:</h4>';
            outputContent += '<p>For loop (0 to 4): ';
            for (let i = 0; i < 5; i++) {
                outputContent += `${i} `;
            }
            outputContent += '</p>';

            let count = 0;
            outputContent += '<p>While loop (0 to 2): ';
            while (count < 3) {
                outputContent += `${count} `;
                count++;
            }
            outputContent += '</p>';

            let j = 0;
            outputContent += '<p>Do-while loop (runs once): ';
            do {
                outputContent += `${j} `;
                j++;
            } while (j < 0); // Condition is false, but runs once
            outputContent += '</p>';

            const person = { name: "Alice", age: 30 };
            outputContent += '<p>For...in loop (person object): ';
            for (let key in person) {
                outputContent += `${key}: ${person[key]}, `;
            }
            outputContent += '</p>';

            const colors = ["red", "green", "blue"];
            outputContent += '<p>For...of loop (colors array): ';
            for (let color of colors) {
                outputContent += `${color} `;
            }
            outputContent += '</p>';

            // Jump Statements
            outputContent += '<h4>Jump Statements:</h4>';
            outputContent += '<p>Break example (loop 0 to 9, breaks at 5): ';
            for (let i = 0; i < 10; i++) {
                if (i === 5) {
                    outputContent += `[BREAK] `;
                    break; // Exit the loop when i is 5
                }
                outputContent += `${i} `;
            }
            outputContent += '</p>';

            outputContent += '<p>Continue example (loop 0 to 4, skips 2): ';
            for (let i = 0; i < 5; i++) {
                if (i === 2) {
                    outputContent += `[SKIP ${i}] `;
                    continue; // Skip iteration when i is 2
                }
                outputContent += `${i} `;
            }
            outputContent += '</p>';

            outputDiv.innerHTML = outputContent;
        });
    }
});