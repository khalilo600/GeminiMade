<?php
// error_handling.php

echo "<h1>PHP Error Handling</h1>";

// 1. Basic Error Reporting Configuration
echo "<h2>1. Basic Error Reporting</h2>";

// Display all errors (for development)
ini_set('display_errors', 1);
ini_set('display_startup_errors', 1);
error_reporting(E_ALL);

echo "<p>Error reporting is set to display all errors (E_ALL).</p>";

// Example of a Notice (accessing an undefined variable)
$undefinedVar; // This will trigger a Notice
echo "<p>Attempting to access an undefined variable: " . (isset($undefinedVar) ? $undefinedVar : '[undefined]') . "</p>";

// Example of a Warning (trying to include a non-existent file)
// include 'non_existent_file.php'; // This will trigger a Warning
echo "<p>Attempting to include a non-existent file (commented out to avoid stopping script).</p>";

// Example of a Fatal Error (calling an undefined function)
// undefined_function(); // This will trigger a Fatal Error and stop script execution
echo "<p>Attempting to call an undefined function (commented out to avoid stopping script).</p>";

// 2. Custom Error Handler
echo "<h2>2. Custom Error Handler</h2>";

function customErrorHandler($errno, $errstr, $errfile, $errline) {
    echo "<p style=\"color: red;\"><b>Custom Error:</b> [$errno] $errstr<br>";
    echo "Error on line $errline in $errfile<br>";
    echo "Aborting script...</p>";
    die(); // Stop script execution
}

// Set custom error handler
set_error_handler("customErrorHandler");

echo "<p>Custom error handler is active. The next error will be handled by it.</p>";

// Trigger a user-defined error (E_USER_WARNING)
trigger_error("This is a custom warning!", E_USER_WARNING);

// This code will not be reached because the custom error handler calls die()
echo "<p>This line will not be displayed.</p>";

// Restore default error handler (if you want to continue with default behavior later)
// restore_error_handler();

// 3. Exception Handling (try...catch)
echo "<h2>3. Exception Handling (try...catch)</h2>";

// Restore default error handler for this section to avoid custom handler's die()
restore_error_handler();

function divide($numerator, $denominator) {
    if ($denominator == 0) {
        throw new Exception("Division by zero is not allowed.");
    }
    return $numerator / $denominator;
}

try {
    echo "<p>10 / 2 = " . divide(10, 2) . "</p>";
    echo "<p>Attempting 10 / 0...</p>";
    echo "<p>10 / 0 = " . divide(10, 0) . "</p>"; // This will throw an exception
    echo "<p>This line will not be executed if an exception is thrown above.</p>";
} catch (Exception $e) {
    echo "<p style=\"color: orange;\">Caught exception: " . $e->getMessage() . "</p>";
} finally {
    echo "<p>Finally block always executes, regardless of exception.</p>";
}

echo "<p>Script continues after try-catch block.</p>";

// 4. Error Logging
echo "<h2>4. Error Logging</h2>";

// Ensure error_log is configured in php.ini or here
// ini_set('log_errors', 1);
// ini_set('error_log', '/path/to/your/php_error.log');

error_log("This is a test log message from error_handling.php");
echo "<p>A message has been sent to the PHP error log (check your server's error logs).</p>";

// Example of a suppressed error that might still be logged if log_errors is on
@file_get_contents('another_non_existent_file.txt');
echo "<p>Attempted to read a non-existent file with @ (error might still be logged).</p>";

?>
