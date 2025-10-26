# 08 - Error Handling

This section covers how to manage and respond to errors and exceptions in PHP, which is crucial for building robust and user-friendly applications.

## Concepts Covered:

1.  **Error Reporting Configuration:**
    *   `ini_set()`: Dynamically setting PHP configuration directives like `display_errors` and `error_reporting`.
    *   `error_reporting()`: Controlling which types of errors are reported.
    *   Different error levels (e.g., `E_ALL`, `E_NOTICE`, `E_WARNING`, `E_ERROR`).
2.  **Custom Error Handler:**
    *   `set_error_handler()`: Registering a user-defined function to handle PHP errors.
    *   `trigger_error()`: Generating a user-level error or warning.
3.  **Exception Handling (`try...catch...finally`):**
    *   `try` block: Contains code that might throw an exception.
    *   `catch` block: Catches and handles exceptions thrown in the `try` block.
    *   `finally` block: (PHP 5.5+) Code that always executes, regardless of whether an exception was thrown or caught.
    *   `throw new Exception()`: Manually throwing an exception.
4.  **Error Logging:**
    *   `error_log()`: Sending error messages to the server's error log or a specified file.
    *   `ini_set('log_errors', 1)`: Enabling error logging.
5.  **Error Control Operator (`@`):** Suppressing errors (use with caution).

## `error_handling.php`

This file demonstrates:

*   How to configure basic error reporting to display all errors during development.
*   Examples of different error types (Notice, Warning, Fatal Error - with Fatal commented out to allow script execution).
*   Setting up and using a custom error handler to intercept and manage PHP errors.
*   Implementing `try...catch...finally` blocks for robust exception handling, including throwing a custom exception.
*   How to log errors using `error_log()`.
*   The effect of the error control operator (`@`).

To view the output, place this file in your web server's document root and access it via your web browser (e.g., `http://localhost/php_curriculum/01_php_fundamentals/08_error_handling/error_handling.php`). Observe how different error types are handled and how the custom handler and exceptions alter script flow.
