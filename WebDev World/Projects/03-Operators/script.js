const outputDiv = document.getElementById('output');

let a = 10;
let b = 5;

outputDiv.innerHTML += `<h2>Arithmetic Operators</h2>`;
outputDiv.innerHTML += `<p>a = ${a}, b = ${b}</p>`;
outputDiv.innerHTML += `<p>a + b = ${a + b}</p>`;
outputDiv.innerHTML += `<p>a - b = ${a - b}</p>`;
outputDiv.innerHTML += `<p>a * b = ${a * b}</p>`;
outputDiv.innerHTML += `<p>a / b = ${a / b}</p>`;
outputDiv.innerHTML += `<p>a % b = ${a % b}</p>`;

outputDiv.innerHTML += `<h2>Assignment Operators</h2>`;
let x = 10;
outputDiv.innerHTML += `<p>Initial x = ${x}</p>`;
x += 5; // x = x + 5
outputDiv.innerHTML += `<p>x += 5; => x = ${x}</p>`;
x -= 3; // x = x - 3
outputDiv.innerHTML += `<p>x -= 3; => x = ${x}</p>`;

outputDiv.innerHTML += `<h2>Comparison Operators</h2>`;
let p = 10;
let q = '10';
outputDiv.innerHTML += `<p>p = ${p}, q = '${q}'</p>`;
outputDiv.innerHTML += `<p>p == q (loose equality) = ${p == q}</p>`;
outputDiv.innerHTML += `<p>p === q (strict equality) = ${p === q}</p>`;
outputDiv.innerHTML += `<p>p != q = ${p != q}</p>`;
outputDiv.innerHTML += `<p>p !== q = ${p !== q}</p>`;
outputDiv.innerHTML += `<p>p > b = ${p > b}</p>`;

outputDiv.innerHTML += `<h2>Logical Operators</h2>`;
let isTrue = true;
let isFalse = false;
outputDiv.innerHTML += `<p>isTrue = ${isTrue}, isFalse = ${isFalse}</p>`;
outputDiv.innerHTML += `<p>isTrue && isFalse = ${isTrue && isFalse}</p>`;
outputDiv.innerHTML += `<p>isTrue || isFalse = ${isTrue || isFalse}</p>`;
outputDiv.innerHTML += `<p>!isTrue = ${!isTrue}</p>`;

console.log("Operators demonstration complete.");