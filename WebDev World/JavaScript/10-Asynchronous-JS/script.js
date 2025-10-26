// script.js for 10-Asynchronous-JS

document.addEventListener('DOMContentLoaded', () => {
    const syncDemoBtn = document.getElementById('syncDemoBtn');
    const callbackDemoBtn = document.getElementById('callbackDemoBtn');
    const promiseDemoBtn = document.getElementById('promiseDemoBtn');
    const asyncAwaitDemoBtn = document.getElementById('asyncAwaitDemoBtn');

    const callbackOutput = document.getElementById('callbackOutput');
    const promiseOutput = document.getElementById('promiseOutput');
    const asyncAwaitOutput = document.getElementById('asyncAwaitOutput');

    // --- Synchronous Demo (Conceptual) ---
    if (syncDemoBtn) {
        syncDemoBtn.addEventListener('click', () => {
            console.log("Sync Demo: Start");
            // In a real browser environment, a long synchronous task would freeze the UI.
            // For demonstration, we'll just log.
            console.log("Sync Demo: This would be a blocking operation.");
            console.log("Sync Demo: End");
        });
    }

    // --- Callbacks Demo ---
    function fetchDataCallback(callback) {
        setTimeout(() => {
            const data = "Data from server (Callback)";
            callback(data);
        }, 1500); // Simulate 1.5-second network request
    }

    if (callbackDemoBtn) {
        callbackDemoBtn.addEventListener('click', () => {
            callbackOutput.textContent = 'Fetching data via callback...';
            console.log("Callback Demo: Start");
            fetchDataCallback(function(data) {
                callbackOutput.textContent = `Callback Demo: Received: ${data}`;
                console.log(`Callback Demo: Received: ${data}`);
            });
            console.log("Callback Demo: End (Note: 'End' logs before 'Received')");
        });
    }

    // --- Promises Demo ---
    function fetchDataPromise() {
        return new Promise((resolve, reject) => {
            setTimeout(() => {
                const success = Math.random() > 0.5; // Simulate success/failure
                if (success) {
                    resolve("Data from server (Promise)");
                } else {
                    reject("Error fetching data (Promise)");
                }
            }, 1500);
        });
    }

    if (promiseDemoBtn) {
        promiseDemoBtn.addEventListener('click', () => {
            promiseOutput.textContent = 'Fetching data via Promise...';
            console.log("Promise Demo: Start");
            fetchDataPromise()
                .then(data => {
                    promiseOutput.textContent = `Promise Demo: Fulfilled: ${data}`;
                    console.log(`Promise Demo: Fulfilled: ${data}`);
                })
                .catch(error => {
                    promiseOutput.textContent = `Promise Demo: Rejected: ${error}`;
                    console.error(`Promise Demo: Rejected: ${error}`);
                })
                .finally(() => {
                    console.log("Promise Demo: Promise finished.");
                });
            console.log("Promise Demo: End (Note: 'End' logs before Promise settles)");
        });
    }

    // --- Async/Await Demo ---
    async function getAndProcessData() {
        asyncAwaitOutput.textContent = 'Fetching data via Async/Await...';
        console.log("Async/Await Demo: Start");
        try {
            const data = await fetchDataPromise(); // Pauses here until Promise resolves
            const processedData = data.toUpperCase();
            asyncAwaitOutput.textContent = `Async/Await Demo: Processed: ${processedData}`;
            console.log(`Async/Await Demo: Processed: ${processedData}`);
        } catch (error) {
            asyncAwaitOutput.textContent = `Async/Await Demo: Caught error: ${error}`;
            console.error(`Async/Await Demo: Caught error: ${error}`);
        } finally {
            console.log("Async/Await Demo: Async function finished.");
        }
        console.log("Async/Await Demo: End of async function.");
    }

    if (asyncAwaitDemoBtn) {
        asyncAwaitDemoBtn.addEventListener('click', () => {
            getAndProcessData();
            console.log("Async/Await Demo: Button click handler finished (async function started).");
        });
    }
});