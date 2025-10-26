// script.js for 19-Debugging

document.addEventListener('DOMContentLoaded', () => {
    const consoleLogBtn = document.getElementById('consoleLogBtn');
    const breakpointBtn = document.getElementById('breakpointBtn');
    const errorScenarioBtn = document.getElementById('errorScenarioBtn');
    const errorOutput = document.getElementById('errorOutput');

    // --- 1. console.log() Demo ---
    if (consoleLogBtn) {
        consoleLogBtn.addEventListener('click', () => {
            console.clear(); // Clear console for fresh demo
            console.log("--- Console.log Demo ---");

            let count = 0;
            console.log("Before loop, count:", count);

            for (let i = 0; i < 3; i++) {
                count++;
                console.log("Inside loop, i:", i, "count:", count);
            }
            console.log("After loop, final count:", count);

            console.warn("This is a warning message.");
            console.error("This is an error message.");
            console.info("This is an informational message.");

            const users = [
                { id: 1, name: "Alice" },
                { id: 2, name: "Bob" }
            ];
            console.table(users);

            console.time("myTimer");
            for (let i = 0; i < 100000; i++) {
                // Simulate some work
            }
            console.timeEnd("myTimer");

            alert("Check your browser's developer console for output!");
        });
    }

    // --- 3. Breakpoint Demo ---
    function calculateProduct(x, y) {
        let product = x * y;
        // debugger; // Uncomment this line to trigger a breakpoint here
        return product;
    }

    if (breakpointBtn) {
        breakpointBtn.addEventListener('click', () => {
            console.log("--- Breakpoint Demo ---");
            console.log("Open your browser's developer tools (F12), go to the Sources tab.");
            console.log("Set a breakpoint on the 'return product;' line in calculateProduct function in script.js.");
            console.log("Or uncomment the 'debugger;' line in the code.");
            console.log("Then click this button again.");

            let val1 = 5;
            let val2 = 10;
            let result = calculateProduct(val1, val2);
            console.log("Product result:", result);
            alert("Check console for messages. If you set a breakpoint, execution should have paused.");
        });
    }

    // --- Common Error Scenario Demo ---
    if (errorScenarioBtn) {
        errorScenarioBtn.addEventListener('click', () => {
            errorOutput.innerHTML = '<h4>Error Scenario Demo:</h4>';
            console.log("--- Error Scenario Demo ---");

            try {
                // Simulate a ReferenceError
                // console.log(nonExistentVariable);

                // Simulate a TypeError
                let obj = null;
                // This will throw a TypeError because obj is null
                console.log(obj.property);

            } catch (error) {
                errorOutput.innerHTML += `<p style="color: red;">Caught an error: <strong>${error.name}</strong>: ${error.message}</p>`;
                console.error("Error caught:", error);
            }

            // Simulate a logical error (e.g., incorrect calculation)
            function calculateAverage(arr) {
                // Intentional logical error: should sum and divide by length
                // For demo, let's just return the first element
                if (!arr || arr.length === 0) return 0;
                return arr[0]; // This is a logical error if average is expected
            }
            const numbers = [10, 20, 30];
            const avg = calculateAverage(numbers);
            errorOutput.innerHTML += `<p>Calculated average of [${numbers}] (logically incorrect): ${avg}</p>`;
            console.log("Logical error example: calculateAverage([10, 20, 30]) returned", avg, "(expected 20)");
        });
    }
});