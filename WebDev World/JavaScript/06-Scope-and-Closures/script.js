// script.js for 06-Scope-and-Closures

document.addEventListener('DOMContentLoaded', () => {
    const demonstrateButton = document.getElementById('demonstrateButton');
    const outputDiv = document.getElementById('output');

    if (demonstrateButton && outputDiv) {
        demonstrateButton.addEventListener('click', () => {
            let outputContent = '<h3>Demonstration Output:</h3>';

            // Global Scope
            const globalVar = "I am global";
            outputContent += '<h4>Global Scope:</h4>';
            outputContent += `<p>Accessing globalVar: ${globalVar}</p>`;

            // Function/Local Scope
            outputContent += '<h4>Function/Local Scope:</h4>';
            function localScopeExample() {
                const localVar = "I am local to the function";
                outputContent += `<p>Inside function: ${localVar}</p>`;
            }
            localScopeExample();
            // Trying to access localVar here would cause an error if not commented out.
            // outputContent += `<p>Outside function (trying to access localVar): ${localVar}</p>`;

            // Block Scope
            outputContent += '<h4>Block Scope:</h4>';
            let blockVarResult = "";
            if (true) {
                let blockVar = "I am block-scoped";
                blockVarResult += `<p>Inside block: ${blockVar}</p>`;
            }
            // Trying to access blockVar here would cause an error if not commented out.
            // blockVarResult += `<p>Outside block (trying to access blockVar): ${blockVar}</p>`;
            outputContent += blockVarResult;

            // Closures
            outputContent += '<h4>Closures:</h4>';

            // makeAdder example
            function makeAdder(x) {
                return function(y) {
                    return x + y;
                };
            }

            const add5 = makeAdder(5);
            const add10 = makeAdder(10);

            outputContent += `<p>add5(2): ${add5(2)}</p>`;  // 7
            outputContent += `<p>add10(2): ${add10(2)}</p>`; // 12

            // createCounter example
            function createCounter() {
                let count = 0; // This 'count' is captured by the closure
                return {
                    increment: function() {
                        count++;
                        return count;
                    },
                    decrement: function() {
                        count--;
                        return count;
                    },
                    getCount: function() {
                        return count;
                    }
                };
            }

            const counter1 = createCounter();
            const counter2 = createCounter(); // Independent counter

            outputContent += `<p>Counter 1 increment: ${counter1.increment()}</p>`; // 1
            outputContent += `<p>Counter 1 increment: ${counter1.increment()}</p>`; // 2
            outputContent += `<p>Counter 1 getCount: ${counter1.getCount()}</p>`;  // 2
            outputContent += `<p>Counter 2 increment: ${counter2.increment()}</p>`; // 1
            outputContent += `<p>Counter 1 decrement: ${counter1.decrement()}</p>`; // 1
            outputContent += `<p>Counter 1 getCount: ${counter1.getCount()}</p>`;  // 1

            outputDiv.innerHTML = outputContent;
        });
    }
});