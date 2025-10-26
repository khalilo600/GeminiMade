# 06 - Superglobals

This section introduces PHP Superglobals, which are built-in variables that are always available in all scopes throughout a script. They are automatically populated by PHP and provide access to various types of information.

## Concepts Covered:

1.  **`$_GET`:** Used to collect form data sent with the `GET` method, and parameters passed in the URL query string.
2.  **`$_POST`:** Used to collect form data sent with the `POST` method.
3.  **`$_REQUEST`:** Contains the contents of `$_GET`, `$_POST`, and `$_COOKIE`.
4.  **`$_SERVER`:** Holds information about the server and execution environment (e.g., headers, paths, script locations).
5.  **`$_SESSION`:** Used to store information about user sessions, making data available across multiple page requests.
6.  **`$_COOKIE`:** Used to store small pieces of information on the client-side (user's browser).
7.  **`$_FILES`:** Used to handle file uploads from forms.
8.  **`$_ENV`:** Contains environment variables.

## `superglobals.php`

This file demonstrates the usage and content of each superglobal variable with examples. To fully test `$_GET` and `$_POST`, you will need to interact with the script via URL parameters or an HTML form.

**To test `$_GET`:** Access the file with URL parameters, e.g., `http://localhost/php_curriculum/01_php_fundamentals/06_superglobals/superglobals.php?name=John&age=30`.

**To test `$_POST`:** Create a simple HTML form (e.g., `form.html` in the same directory) that posts data to `superglobals.php`:

```html
<!-- form.html -->
<!DOCTYPE html>
<html>
<head>
    <title>POST Test Form</title>
</head>
<body>
    <form action="superglobals.php" method="post">
        Name: <input type="text" name="p_name"><br>
        Email: <input type="text" name="p_email"><br>
        <input type="submit" value="Submit">
    </form>
</body>
</html>
```

**To test `$_SESSION`:** Refresh the `superglobals.php` page multiple times to see the session counter increment.

**To test `$_COOKIE`:** Refresh the `superglobals.php` page once after the cookie is set to see its value.

To view the output, place this file (and optionally `form.html`) in your web server's document root and access it via your web browser (e.g., `http://localhost/php_curriculum/01_php_fundamentals/06_superglobals/superglobals.php`).
