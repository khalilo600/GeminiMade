// script.js for 03-Operators

document.addEventListener('DOMContentLoaded', () => {
    const demonstrateButton = document.getElementById('demonstrateButton');
    const outputDiv = document.getElementById('output');

    if (demonstrateButton && outputDiv) {
        demonstrateButton.addEventListener('click', () => {
            let outputContent = '<h3>Demonstration Output:</h3>';

            // 1. Assignment Operators
            outputContent += '<h4>Assignment Operators:</h4>';
            let x = 10;
            outputContent += `<p>Initial x: ${x}</p>`;
            x += 5; // x = x + 5
            outputContent += `<p>x += 5; -> x: ${x}</p>`;
            x -= 2; // x = x - 2
            outputContent += `<p>x -= 2; -> x: ${x}</p>`;
            x *= 3; // x = x * 3
            outputContent += `<p>x *= 3; -> x: ${x}</p>`;
            x /= 5; // x = x / 5
            outputContent += `<p>x /= 5; -> x: ${x}</p>`;
            x %= 2; // x = x % 2
            outputContent += `<p>x %= 2; -> x: ${x}</p>`;

            // 2. Arithmetic Operators
            outputContent += '<h4>Arithmetic Operators:</h4>';
            let a = 10;
            let b = 3;
            outputContent += `<p>a = ${a}, b = ${b}</p>`;
            outputContent += `<p>a + b = ${a + b}</p>`;
            outputContent += `<p>a - b = ${a - b}</p>`;
            outputContent += `<p>a * b = ${a * b}</p>`;
            outputContent += `<p>a / b = ${a / b}</p>`;
            outputContent += `<p>a % b = ${a % b}</p>`;
            outputContent += `<p>a ** b (a to the power of b) = ${a ** b}</p>`;
            a++; // increment
            outputContent += `<p>a++ -> a: ${a}</p>`;
            b--; // decrement
            outputContent += `<p>b-- -> b: ${b}</p>`;

            // 3. Comparison Operators
            outputContent += '<h4>Comparison Operators:</h4>';
            outputContent += `<p>5 == "5": ${5 == "5"} (loose equality)</p>`;
            outputContent += `<p>5 === "5": ${5 === "5"} (strict equality)</p>`;
            outputContent += `<p>10 > 5: ${10 > 5}</p>`;
            outputContent += `<p>10 <= 5: ${10 <= 5}</p>`;

            // 4. Logical Operators
            outputContent += '<h4>Logical Operators:</h4>';
            let isAdult = true;
            let hasLicense = false;
            outputContent += `<p>isAdult = ${isAdult}, hasLicense = ${hasLicense}</p>`;
            outputContent += `<p>isAdult && hasLicense: ${isAdult && hasLicense}</p>`;
            outputContent += `<p>isAdult || hasLicense: ${isAdult || hasLicense}</p>`;
            outputContent += `<p>!isAdult: ${!isAdult}</p>`;

            // 5. String Operators
            outputContent += '<h4>String Operators:</h4>';
            let firstName = "Jane";
            let lastName = "Doe";
            outputContent += `<p>firstName + " " + lastName: ${firstName + " " + lastName}</p>`;

            // 6. Ternary (Conditional) Operator
            outputContent += '<h4>Ternary Operator:</h4>';
            let currentAge = 22;
            let drivingStatus = (currentAge >= 16) ? "Can Drive" : "Cannot Drive";
            outputContent += `<p>Age ${currentAge}: ${drivingStatus}</p>`;

            // 7. Type Operators
            outputContent += '<h4>Type Operators:</h4>';
            outputContent += `<p>typeof 123: ${typeof 123}</p>`;
            outputContent += `<p>typeof "hello": ${typeof "hello"}</p>`;
            outputContent += `<p>typeof {}: ${typeof {}}</p>`;
            outputContent += `<p>[] instanceof Array: ${[] instanceof Array}</p>`;

            // Operator Precedence
            outputContent += '<h4>Operator Precedence:</h4>';
            let prec1 = 5 + 3 * 2; // 3 * 2 = 6, then 5 + 6 = 11
            let prec2 = (5 + 3) * 2; // 5 + 3 = 8, then 8 * 2 = 16
            outputContent += `<p>5 + 3 * 2 = ${prec1}</p>`;
            outputContent += `<p>(5 + 3) * 2 = ${prec2}</p>`;

            outputDiv.innerHTML = outputContent;
        });
    }
});