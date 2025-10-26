<?php
// operators.php

echo "<h1>PHP Operators</h1>";

// 1. Arithmetic Operators
echo "<h2>1. Arithmetic Operators</h2>";
$a = 10;
$b = 3;

echo "\$a = " . $a . ", \$b = " . $b . "<br>";
echo "Addition (\$a + \$b): " . ($a + $b) . "<br>"; // 13
echo "Subtraction (\$a - \$b): " . ($a - $b) . "<br>"; // 7
echo "Multiplication (\$a * \$b): " . ($a * $b) . "<br>"; // 30
echo "Division (\$a / \$b): " . ($a / $b) . "<br>"; // 3.333...
echo "Modulus (\$a % \$b): " . ($a % $b) . "<br>"; // 1 (remainder)
echo "Exponentiation (\$a ** \$b): " . ($a ** $b) . "<br>"; // 1000 (10 to the power of 3)

// 2. Assignment Operators
echo "<h2>2. Assignment Operators</h2>";
$x = 100;
echo "\$x = " . $x . "<br>"; // 100
$x += 50; // $x = $x + 50
echo "\$x += 50: " . $x . "<br>"; // 150
$y = 20;
$y -= 10; // $y = $y - 10
echo "\$y -= 10: " . $y . "<br>"; // 10
$z = 5;
$z *= 4; // $z = $z * 4
echo "\$z *= 4: " . $z . "<br>"; // 20
$w = 100;
$w /= 20; // $w = $w / 20
echo "\$w /= 20: " . $w . "<br>"; // 5
$str = "Hello";
$str .= " World!"; // $str = $str . " World!"
echo "\$str .= \" World!\": " . $str . "<br>"; // Hello World!

// 3. Comparison Operators
echo "<h2>3. Comparison Operators</h2>";
$p = 10;
$q = "10";

echo "\$p = " . $p . ", \$q = \"" . $q . "\"<br>";
echo "Equal (\$p == \$q): "; var_dump($p == $q); echo "<br>"; // true (value only)
echo "Identical (\$p === \$q): "; var_dump($p === $q); echo "<br>"; // false (value and type)
echo "Not Equal (\$p != \$q): "; var_dump($p != $q); echo "<br>"; // false
echo "Not Equal (\$p <> \$q): "; var_dump($p <> $q); echo "<br>"; // false
echo "Not Identical (\$p !== \$q): "; var_dump($p !== $q); echo "<br>"; // true
echo "Greater Than (\$p > \$b): "; var_dump($p > $b); echo "<br>"; // true (10 > 3)
echo "Less Than (\$p < \$b): "; var_dump($p < $b); echo "<br>"; // false
echo "Greater Than or Equal (\$p >= \$q): "; var_dump($p >= $q); echo "<br>"; // true
echo "Less Than or Equal (\$p <= \$q): "; var_dump($p <= $q); echo "<br>"; // true
echo "Spaceship (\$a <=> \$b): "; var_dump($a <=> $b); echo "<br>"; // 1 (if $a > $b)
echo "Spaceship (\$b <=> \$a): "; var_dump($b <=> $a); echo "<br>"; // -1 (if $b < $a)
echo "Spaceship (\$p <=> \$q): "; var_dump($p <=> $q); echo "<br>"; // 0 (if $p == $q)

// 4. Logical Operators
echo "<h2>4. Logical Operators</h2>";
$age = 25;
$has_license = true;

echo "\$age = " . $age . ", \$has_license = "; var_dump($has_license); echo "<br>";
echo "And (&&): (\$age > 18 && \$has_license): "; var_dump($age > 18 && $has_license); echo "<br>"; // true
echo "Or (||): (\$age < 18 || \$has_license): "; var_dump($age < 18 || $has_license); echo "<br>"; // true
echo "Not (!): !\$has_license: "; var_dump(!$has_license); echo "<br>"; // false
echo "Xor (xor): (\$age > 30 xor \$has_license): "; var_dump($age > 30 xor $has_license); echo "<br>"; // true (one is true, other is false)

// 5. Increment/Decrement Operators
echo "<h2>5. Increment/Decrement Operators</h2>";
$counter = 5;
echo "\$counter = " . $counter . "<br>"; // 5
echo "Pre-increment (++\$counter): " . (++$counter) . "<br>"; // 6, then $counter is 6
echo "\$counter after pre-increment: " . $counter . "<br>"; // 6
echo "Post-increment (\$counter++): " . ($counter++) . "<br>"; // 6, then $counter is 7
echo "\$counter after post-increment: " . $counter . "<br>"; // 7
echo "Pre-decrement (--\$counter): " . (--$counter) . "<br>"; // 6, then $counter is 6
echo "Post-decrement (\$counter--): " . ($counter--) . "<br>"; // 6, then $counter is 5
echo "\$counter after post-decrement: " . $counter . "<br>"; // 5

// 6. String Operators
echo "<h2>6. String Operators</h2>";
$firstName = "Jane";
$lastName = "Doe";
$fullName = $firstName . " " . $lastName; // Concatenation
echo "Full Name: " . $fullName . "<br>";
$greeting = "Hello";
$greeting .= " World!"; // Concatenation assignment
echo "Greeting: " . $greeting . "<br>";

// 7. Array Operators (briefly, more in Array module)
echo "<h2>7. Array Operators</h2>";
$array1 = ["a" => "red", "b" => "green"];
$array2 = ["c" => "blue", "d" => "yellow"];
$array3 = ["a" => "red", "b" => "green"];
$array4 = ["a" => "red", "b" => "blue"];

echo "Union (\$array1 + \$array2): "; var_dump($array1 + $array2); echo "<br>"; // Combines arrays
echo "Equality (\$array1 == \$array3): "; var_dump($array1 == $array3); echo "<br>"; // true (same key/value pairs)
echo "Equality (\$array1 == \$array4): "; var_dump($array1 == $array4); echo "<br>"; // false
echo "Identity (\$array1 === \$array3): "; var_dump($array1 === $array3); echo "<br>"; // true (same key/value pairs in same order and type)

// 8. Null Coalescing Operator (PHP 7+)
echo "<h2>8. Null Coalescing Operator (??)</h2>";
$username = $_GET["user"] ?? 'Guest';
echo "Username (from GET or default): " . $username . "<br>";

// 9. Error Control Operator (@)
echo "<h2>9. Error Control Operator (@)</h2>";
// @ suppresses errors. Use with caution, as it can hide critical issues.
$file_content = @file_get_contents("non_existent_file.txt");
if ($file_content === false) {
    echo "<p>Attempted to read a non-existent file (error suppressed).</p>";
}

?>