# 07 - Form Handling

This section covers how to handle HTML forms in PHP, including processing submitted data, basic validation, and sanitization.

## Concepts Covered:

1.  **GET vs. POST Methods:**
    *   **GET:** Appends form data to the URL, visible to everyone, limited data size. Suitable for non-sensitive data or search queries.
    *   **POST:** Appends form data inside the body of the HTTP request, not visible in the URL, no size limits. Suitable for sensitive data or large amounts of data.
2.  **`$_GET` and `$_POST` Superglobals:** How to access submitted form data using these superglobal arrays.
3.  **`$_SERVER["REQUEST_METHOD"]`:** Checking which HTTP method was used to submit the form.
4.  **Input Validation:** Ensuring that user input meets specific criteria (e.g., email format, required fields).
5.  **Input Sanitization:** Cleaning user input to prevent malicious code injection (e.g., `htmlspecialchars()`, `trim()`, `stripslashes()`).
6.  **`htmlspecialchars()`:** Converts special characters to HTML entities, preventing XSS attacks.
7.  **`filter_var()`:** A powerful function for validating and sanitizing various types of input (e.g., email, URL).

## `form_handling.php`

This file demonstrates:

*   An HTML form that submits data using the `POST` method to itself (`$_SERVER["PHP_SELF"]`).
*   Processing form data using `$_POST`.
*   Basic server-side validation for required fields, name format, and email format.
*   Sanitization of input data using `trim()`, `stripslashes()`, and `htmlspecialchars()`.
*   Displaying error messages for invalid input.
*   Retaining valid input in form fields after submission.
*   A separate example demonstrating form submission using the `GET` method.

To view the output, place this file in your web server's document root and access it via your web browser (e.g., `http://localhost/php_curriculum/01_php_fundamentals/07_form_handling/form_handling.php`). Interact with both the POST and GET forms to see their behavior.
