<?php
// superglobals.php

echo "<h1>PHP Superglobals</h1>";

echo "<p>Superglobals are built-in variables that are always available in all scopes.</p>";

// 1. $_GET - Used to collect form data after submitting an HTML form with method="get"
echo "<h2>1. $_GET</h2>";
// To test: access this file as superglobals.php?name=John&age=30
if (isset($_GET['name'])) {
    echo "<p>Hello, " . htmlspecialchars($_GET['name']) . "!</p>";
}
if (isset($_GET['age'])) {
    echo "<p>Your age is: " . htmlspecialchars($_GET['age']) . "</p>";
}
echo "<p>Full $_GET array: "; print_r($_GET); echo "</p>";

// 2. $_POST - Used to collect form data after submitting an HTML form with method="post"
echo "<h2>2. $_POST</h2>";
// To test: create a form that posts to this file
// Example form (save as form.html in the same directory):
/*
<form action="superglobals.php" method="post">
  Name: <input type="text" name="p_name"><br>
  Email: <input type="text" name="p_email"><br>
  <input type="submit" value="Submit">
</form>
*/
if (isset($_POST['p_name'])) {
    echo "<p>Posted Name: " . htmlspecialchars($_POST['p_name']) . "</p>";
}
if (isset($_POST['p_email'])) {
    echo "<p>Posted Email: " . htmlspecialchars($_POST['p_email']) . "</p>";
}
echo "<p>Full $_POST array: "; print_r($_POST); echo "</p>";

// 3. $_REQUEST - Contains the contents of $_GET, $_POST, and $_COOKIE
echo "<h2>3. $_REQUEST</h2>";
// Combines GET, POST, and COOKIE data
echo "<p>Full $_REQUEST array: "; print_r($_REQUEST); echo "</p>";

// 4. $_SERVER - Holds information about the server and execution environment
echo "<h2>4. $_SERVER</h2>";
echo "<p>Server Name: " . $_SERVER['SERVER_NAME'] . "</p>";
echo "<p>Request Method: " . $_SERVER['REQUEST_METHOD'] . "</p>";
echo "<p>Document Root: " . $_SERVER['DOCUMENT_ROOT'] . "</p>";
echo "<p>Script Filename: " . $_SERVER['SCRIPT_FILENAME'] . "</p>";
echo "<p>Remote Address: " . $_SERVER['REMOTE_ADDR'] . "</p>";
echo "<p>User Agent: " . $_SERVER['HTTP_USER_AGENT'] . "</p>";
echo "<p>Full $_SERVER array (partial output for brevity):</p><pre>";
// print_r($_SERVER); // Uncomment for full $_SERVER array
echo "</pre>";

// 5. $_SESSION - Used to store information about user sessions
echo "<h2>5. $_SESSION</h2>";
session_start(); // Must be called before accessing $_SESSION

if (!isset($_SESSION['views'])) {
    $_SESSION['views'] = 0;
}
$_SESSION['views']++;
echo "<p>Page views in this session: " . $_SESSION['views'] . "</p>";

// To destroy a session:
// session_unset(); // unset all session variables
// session_destroy(); // destroy the session
echo "<p>Full $_SESSION array: "; print_r($_SESSION); echo "</p>";

// 6. $_COOKIE - Used to store small pieces of information on the client-side
echo "<h2>6. $_COOKIE</h2>";
$cookie_name = "user";
$cookie_value = "Alex";
$expiration_time = time() + (86400 * 30); // 30 days

// setcookie(name, value, expire, path, domain, secure, httponly);
setcookie($cookie_name, $cookie_value, $expiration_time, "/"); // Set a cookie

if (isset($_COOKIE[$cookie_name])) {
    echo "<p>Cookie \"" . $cookie_name . "\" is set! Value is: " . htmlspecialchars($_COOKIE[$cookie_name]) . "</p>";
} else {
    echo "<p>Cookie \"" . $cookie_name . "\" is not set yet (or expired).</p>";
    echo "<p>Refresh the page to see the cookie value after it's set.</p>";
}
echo "<p>Full $_COOKIE array: "; print_r($_COOKIE); echo "</p>";

// 7. $_FILES - Used to handle file uploads
echo "<h2>7. $_FILES</h2>";
// This superglobal is populated when a form with enctype=\"multipart/form-data\" is submitted.
// We will cover file uploads in a dedicated section.

echo "<p>Full $_FILES array: "; print_r($_FILES); echo "</p>";

// 8. $_ENV - Contains environment variables (often empty or limited in web contexts)
echo "<h2>8. $_ENV</h2>";
echo "<p>Full $_ENV array (often empty or limited): "; print_r($_ENV); echo "</p>";

?>