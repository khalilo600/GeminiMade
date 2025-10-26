<?php
// This is basic_syntax.php

/*
 * PHP Tags:
 * The most common and recommended tag is the standard PHP tag: <?php ... ?>
 * Anything outside these tags is treated as plain HTML.
 */

// Example of PHP embedded in HTML
?>
<!DOCTYPE html>
<html>
<head>
    <title>PHP Basic Syntax</title>
</head>
<body>

    <h1>PHP Basic Syntax - Tags and Comments</h1>

    <?php
    echo "<p>Hello from PHP inside HTML!</p>";
    ?>

    <?php
    # Single-line comment (Unix Shell style)
    // Single-line comment (C++ style)

    /*
     * Multi-line comment block.
     * This can span several lines.
     */

    echo "<p>Comments help explain the code.</p>";

    // Best practice: Omit the closing ?> tag if the file contains only PHP code.
    ?>

    <h1>PHP Basic Syntax - Variables and Data Types</h1>

    <?php
    // --- Variables ---
    // Variables start with a $ sign.
    // They must start with a letter or underscore, not a number.
    // They can contain alphanumeric characters and underscores.
    // Variable names are case-sensitive.
    $name = "Alice";
    $age = 30;
    $height = 1.75; // meters
    $is_student = true;
    $favorite_fruits = ["apple", "banana"]; // An array
    $null_variable = null;

    echo "<p>Name: " . $name . "</p>";
    echo "<p>Age: " . $age . "</p>";
    echo "<p>Height: " . $height . "</p>";
    echo "<p>Is Student: " . ($is_student ? "Yes" : "No") . "</p>";
    echo "<p>Favorite Fruit (first): " . $favorite_fruits[0] . "</p>";
    echo "<p>Null Variable: " . (is_null($null_variable) ? "NULL" : "Not NULL") . "</p>";

    // --- Data Types ---
    echo "<h3>Data Type Inspection (using var_dump):</h3>";
    var_dump($name); echo "<br>"; // string
    var_dump($age); echo "<br>"; // int
    var_dump($height); echo "<br>"; // float
    var_dump($is_student); echo "<br>"; // bool
    var_dump($favorite_fruits); echo "<br>"; // array
    var_dump($null_variable); echo "<br>"; // null

    // Example of a simple object (more in OOP module)
    class Person {
        public $name;
        public function __construct($name) {
            $this->name = $name;
        }
    }
    $person_obj = new Person("Bob");
    var_dump($person_obj); echo "<br>"; // object
    ?>

</body>
</html>