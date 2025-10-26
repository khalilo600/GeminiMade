<?php
// control_structures.php

echo "<h1>PHP Control Structures</h1>";

// 1. Conditional Statements (if, else if, else)
echo "<h2>1. Conditional Statements</h2>";
$age = 20;

if ($age < 12) {
    echo "<p>You are a child.</p>";
} elseif ($age < 18) {
    echo "<p>You are a teenager.</p>";
} else {
    echo "<p>You are an adult.</p>";
}

$score = 85;
$grade = '';

if ($score >= 90) {
    $grade = 'A';
} elseif ($score >= 80) {
    $grade = 'B';
} elseif ($score >= 70) {
    $grade = 'C';
} elseif ($score >= 60) {
    $grade = 'D';
} else {
    $grade = 'F';
}
echo "<p>With a score of $score, your grade is $grade.</p>";

// 2. Switch Statement
echo "<h2>2. Switch Statement</h2>";
$dayOfWeek = 3; // 1 for Monday, 2 for Tuesday, etc.

switch ($dayOfWeek) {
    case 1:
        echo "<p>It's Monday!</p>";
        break;
    case 2:
        echo "<p>It's Tuesday!</p>";
        break;
    case 3:
        echo "<p>It's Wednesday!</p>";
        break;
    case 4:
        echo "<p>It's Thursday!</p>";
        break;
    case 5:
        echo "<p>It's Friday!</p>";
        break;
    default:
        echo "<p>It's the weekend!</p>";
        break;
}

// 3. Loops (for)
echo "<h2>3. For Loop</h2>";
for ($i = 0; $i < 5; $i++) {
    echo "<p>For loop iteration: $i</p>";
}

// 4. Loops (while)
echo "<h2>4. While Loop</h2>";
$count = 0;
while ($count < 3) {
    echo "<p>While loop iteration: $count</p>";
    $count++;
}

// 5. Loops (do-while)
echo "<h2>5. Do-While Loop</h2>";
$j = 0;
do {
    echo "<p>Do-While loop iteration: $j</p>";
    $j++;
} while ($j < 2);

// 6. Loops (foreach - for arrays)
echo "<h2>6. Foreach Loop</h2>";
$colors = ["red", "green", "blue"];

echo "<p>Colors:</p><ul>";
foreach ($colors as $color) {
    echo "<li>$color</li>";
}
echo "</ul>";

$person = [
    "name" => "Bob",
    "age" => 28,
    "city" => "New York"
];

echo "<p>Person Details:</p><ul>";
foreach ($person as $key => $value) {
    echo "<li>$key: $value</li>";
}
echo "</ul>";

// 7. Break and Continue
echo "<h2>7. Break and Continue</h2>";

echo "<p>Break example (loop stops at 3):</p>";
for ($k = 0; $k < 10; $k++) {
    if ($k == 3) {
        break; // Exit the loop
    }
    echo "$k ";
}
echo "<br>";

echo "<p>Continue example (skips 3):</p>";
for ($l = 0; $l < 5; $l++) {
    if ($l == 3) {
        continue; // Skip current iteration
    }
    echo "$l ";
}
echo "<br>";

?>