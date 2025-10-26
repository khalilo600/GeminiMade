const outputDiv = document.getElementById('output');

function logOutput(message) {
    outputDiv.innerHTML += `<p>${message}</p>`;
    console.log(message);
}

logOutput("<h2>Callbacks</h2>");
function fetchDataWithCallback(callback) {
    logOutput("Fetching data with callback...");
    setTimeout(() => {
        const data = "Data from server (callback)";
        callback(data);
    }, 1000);
}

fetchDataWithCallback((data) => {
    logOutput(`Received: ${data}`);
});

logOutput("<h2>Promises</h2>");
function fetchDataWithPromise() {
    logOutput("Fetching data with Promise...");
    return new Promise((resolve, reject) => {
        setTimeout(() => {
            const success = true;
            if (success) {
                resolve("Data from server (Promise)");
            } else {
                reject("Failed to fetch data (Promise)");
            }
        }, 1500);
    });
}

fetchDataWithPromise()
    .then((data) => {
        logOutput(`Received: ${data}`);
    })
    .catch((error) => {
        logOutput(`Error: ${error}`);
    });

logOutput("<h2>Async/Await</h2>");
async function fetchDataWithAsyncAwait() {
    logOutput("Fetching data with async/await...");
    try {
        const response = await fetch('https://jsonplaceholder.typicode.com/todos/1');
        const data = await response.json();
        logOutput(`Received (async/await): ${JSON.stringify(data.title)}`);
    } catch (error) {
        logOutput(`Error (async/await): ${error.message}`);
    }
}

fetchDataWithAsyncAwait();

logOutput("Asynchronous JavaScript demonstration complete.");