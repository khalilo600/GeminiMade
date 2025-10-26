// script.js for 02-Variables-and-Data-Types

document.addEventListener('DOMContentLoaded', () => {
    const demonstrateButton = document.getElementById('demonstrateButton');
    const outputDiv = document.getElementById('output');

    if (demonstrateButton && outputDiv) {
        demonstrateButton.addEventListener('click', () => {
            let outputContent = '<h3>Demonstration Output:</h3>';

            // 1. Variable Declarations
            outputContent += '<h4>Variable Declarations:</h4>';
            var varVariable = "I am var";
            let letVariable = "I am let";
            const constVariable = "I am const";

            outputContent += `<p>varVariable: ${varVariable} (can be reassigned, function-scoped)</p>`;
            outputContent += `<p>letVariable: ${letVariable} (can be reassigned, block-scoped)</p>`;
            outputContent += `<p>constVariable: ${constVariable} (cannot be reassigned, block-scoped)</p>`;

            // Reassigning let and var (const will throw an error if uncommented)
            varVariable = "var changed";
            letVariable = "let changed";
            // constVariable = "const changed"; // This would cause a TypeError
            outputContent += `<p>varVariable after reassign: ${varVariable}</p>`;
            outputContent += `<p>letVariable after reassign: ${letVariable}</p>`;

            // 2. Data Types
            outputContent += '<h4>Data Types:</h4>';
            let str = "Hello";
            let num = 123;
            let bool = true;
            let und = undefined;
            let nul = null;
            let sym = Symbol('unique');
            let bigInt = 9007199254740991n; // Example BigInt
            let obj = { key: "value" };
            let arr = [1, 2, 3];

            outputContent += `<p>String: ${str} (type: ${typeof str})</p>`;
            outputContent += `<p>Number: ${num} (type: ${typeof num})</p>`;
            outputContent += `<p>Boolean: ${bool} (type: ${typeof bool})</p>`;
            outputContent += `<p>Undefined: ${und} (type: ${typeof und})</p>`;
            outputContent += `<p>Null: ${nul} (type: ${typeof nul}) - <i>Note: typeof null is 'object' which is a historical bug.</i></p>`;
            outputContent += `<p>Symbol: ${String(sym)} (type: ${typeof sym})</p>`;
            outputContent += `<p>BigInt: ${bigInt} (type: ${typeof bigInt})</p>`;
            outputContent += `<p>Object: ${JSON.stringify(obj)} (type: ${typeof obj})</p>`;
            outputContent += `<p>Array: ${arr} (type: ${typeof arr}) - <i>Note: typeof array is 'object'.</i></p>`;

            // 3. Type Coercion
            outputContent += '<h4>Type Coercion:</h4>';
            let coercion1 = 10 + "5"; // Number to String
            let coercion2 = 10 * "5"; // String to Number
            let coercion3 = true + "abc"; // Boolean to String
            let coercion4 = true + 1; // Boolean to Number

            outputContent += `<p>10 + "5" = "${coercion1}" (type: ${typeof coercion1})</p>`;
            outputContent += `<p>10 * "5" = ${coercion2} (type: ${typeof coercion2})</p>`;
            outputContent += `<p>true + "abc" = "${coercion3}" (type: ${typeof coercion3})</p>`;
            outputContent += `<p>true + 1 = ${coercion4} (type: ${typeof coercion4})</p>`;

            outputDiv.innerHTML = outputContent;
        });
    }
});