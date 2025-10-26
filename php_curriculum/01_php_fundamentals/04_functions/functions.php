<?php
// functions.php

echo "<h1>PHP Functions</h1>";

// 1. Defining and Calling a Simple Function
echo "<h2>1. Simple Function</h2>";

function greetUser() {
    echo "<p>Hello, welcome to the world of functions!</p>";
}

greetUser(); // Call the function
greetUser(); // Call it again

// 2. Function with Parameters
echo "<h2>2. Function with Parameters</h2>";

function greetWithName($name) {
    echo "<p>Hello, $name!</p>";
}

greetWithName("Alice");
greetWithName("Bob");

// 3. Function with Default Parameter Values
echo "<h2>3. Function with Default Parameter Values</h2>";

function sendMessage($message, $recipient = "Guest") {
    echo "<p>To $recipient: $message</p>";
}

sendMessage("How are you?"); // Uses default recipient
sendMessage("Nice to meet you!", "Charlie");

// 4. Function with Return Value
echo "<h2>4. Function with Return Value</h2>";

function addNumbers($num1, $num2) {
    $sum = $num1 + $num2;
    return $sum;
}

$result = addNumbers(5, 7);
echo "<p>The sum of 5 and 7 is: $result</p>";
echo "<p>The sum of 10 and 20 is: " . addNumbers(10, 20) . "</p>";

// 5. Type Declarations (PHP 7+)
echo "<h2>5. Type Declarations</h2>";

function multiply(int $a, int $b): int {
    return $a * $b;
}

echo "<p>5 * 4 = " . multiply(5, 4) . "</p>";
// This would cause a TypeError if strict_types is enabled and you pass a non-integer
// echo "<p>5 * 4.5 = " . multiply(5, 4.5) . "</p>";

// 6. Variable Scope
echo "<h2>6. Variable Scope</h2>";

$globalVar = "I am global"; // Global scope

function testScope() {
    $localVar = "I am local"; // Local scope
    echo "<p>Inside function: $localVar</p>";
    // echo "<p>Inside function: $globalVar</p>"; // This would cause an error (undefined variable)

    // To access global variables inside a function:
    global $globalVar;
    echo "<p>Inside function (accessing global): $globalVar</p>";
}

testScope();
echo "<p>Outside function: $globalVar</p>";
// echo "<p>Outside function: $localVar</p>"; // This would cause an error (undefined variable)

// 7. Built-in Functions (Examples)
echo "<h2>7. Built-in Functions</h2>";

// String functions
$text = "  Hello World  ";
echo "<p>Original: '" . $text . "'</p>";
echo "<p>Trimmed: '" . trim($text) . "'</p>";
echo "<p>Length: " . strlen($text) . "</p>";
echo "<p>Uppercase: " . strtoupper($text) . "</p>";

// Math functions
echo "<p>Random number (1-10): " . rand(1, 10) . "</p>";
echo "<p>Square root of 16: " . sqrt(16) . "</p>";

// Date functions
echo "<p>Current date: " . date("Y-m-d H:i:s") . "</p>";

?>