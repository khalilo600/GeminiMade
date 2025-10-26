const outputDiv = document.getElementById('output');

function logOutput(message) {
    outputDiv.innerHTML += `<p>${message}</p>`;
    console.log(message);
}

logOutput("<h2>If/Else Statement</h2>");
let temperature = 25;
if (temperature > 30) {
    logOutput(`It's hot! (${temperature}°C)`);
} else if (temperature > 20) {
    logOutput(`It's warm. (${temperature}°C)`);
} else {
    logOutput(`It's cool. (${temperature}°C)`);
}

logOutput("<h2>Switch Statement</h2>");
let day = "Monday";
switch (day) {
    case "Monday":
        logOutput("Start of the week.");
        break;
    case "Friday":
        logOutput("Almost the weekend!");
        break;
    default:
        logOutput("Mid-week or weekend day.");
}

logOutput("<h2>For Loop</h2>");
for (let i = 0; i < 3; i++) {
    logOutput(`For loop iteration: ${i}`);
}

logOutput("<h2>While Loop</h2>");
let count = 0;
while (count < 3) {
    logOutput(`While loop iteration: ${count}`);
    count++;
}

logOutput("<h2>Do-While Loop</h2>");
let i = 0;
do {
    logOutput(`Do-While loop iteration: ${i}`);
    i++;
} while (i < 3);

logOutput("Control flow demonstration complete.");