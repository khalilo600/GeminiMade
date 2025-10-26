<?php
// arrays.php

echo "<h1>PHP Arrays</h1>";

// 1. Indexed Arrays
echo "<h2>1. Indexed Arrays</h2>";
$fruits = ["Apple", "Banana", "Cherry"];
// Or: $fruits = array("Apple", "Banana", "Cherry");

echo "<p>First fruit: " . $fruits[0] . "</p>";
echo "<p>Second fruit: " . $fruits[1] . "</p>";

// Adding elements to an indexed array
$fruits[] = "Date"; // Adds to the end
echo "<p>All fruits: ";
print_r($fruits); // print_r is good for arrays
echo "</p>";

// 2. Associative Arrays
echo "<h2>2. Associative Arrays</h2>";
$person = [
    "name" => "Alice",
    "age" => 30,
    "city" => "New York"
];
// Or: $person = array("name" => "Alice", ...);

echo "<p>Person's name: " . $person["name"] . "</p>";
echo "<p>Person's age: " . $person["age"] . "</p>";

// Adding elements to an associative array
$person["occupation"] = "Engineer";
echo "<p>Person details: ";
print_r($person);
echo "</p>";

// 3. Multidimensional Arrays
echo "<h2>3. Multidimensional Arrays</h2>";
$cars = [
    ["Volvo", 22, 18],
    ["BMW", 15, 13],
    ["Saab", 5, 2]
];

echo "<p>" . $cars[0][0] . ": In stock: " . $cars[0][1] . ", sold: " . $cars[0][2] . ".</p>";
echo "<p>" . $cars[1][0] . ": In stock: " . $cars[1][1] . ", sold: " . $cars[1][2] . ".</p>";

// Example with associative multidimensional array
$students = [
    "John" => ["math" => 90, "science" => 85],
    "Jane" => ["math" => 95, "science" => 92]
];

echo "<p>John's math score: " . $students["John"]["math"] . "</p>";

// 4. Array Functions
echo "<h2>4. Array Functions</h2>";

$numbers = [4, 2, 8, 1, 5];
$more_fruits = ["Orange", "Grape"];

echo "<p>Original numbers: "; print_r($numbers); echo "</p>";

// count() - Get the number of elements
echo "<p>Number of elements in \$numbers: " . count($numbers) . "</p>";

// sort() - Sort an indexed array in ascending order
sort($numbers);
echo "<p>Sorted numbers (asc): "; print_r($numbers); echo "</p>";

// rsort() - Sort an indexed array in descending order
rsort($numbers);
echo "<p>Sorted numbers (desc): "; print_r($numbers); echo "</p>";

// asort() - Sort an associative array by value (ascending)
$age_map = ["Peter" => "35", "Ben" => "37", "Joe" => "43"];
asort($age_map);
echo "<p>Sorted age_map by value: "; print_r($age_map); echo "</p>";

// ksort() - Sort an associative array by key (ascending)
ksort($age_map);
echo "<p>Sorted age_map by key: "; print_r($age_map); echo "</p>";

// array_push() - Push one or more elements onto the end of array
array_push($fruits, "Grapefruit", "Kiwi");
echo "<p>Fruits after push: "; print_r($fruits); echo "</p>";

// array_pop() - Pop the last element off the end of array
$last_fruit = array_pop($fruits);
echo "<p>Popped fruit: " . $last_fruit . "</p>";
echo "<p>Fruits after pop: "; print_r($fruits); echo "</p>";

// array_merge() - Merge one or more arrays
$all_fruits = array_merge($fruits, $more_fruits);
echo "<p>Merged fruits: "; print_r($all_fruits); echo "</p>";

// in_array() - Check if a value exists in an array
echo "<p>Is 'Apple' in \$fruits? "; var_dump(in_array("Apple", $fruits)); echo "</p>";
echo "<p>Is 'Mango' in \$fruits? "; var_dump(in_array("Mango", $fruits)); echo "</p>";

// array_keys() - Return all the keys of an array
echo "<p>Keys of \$person: "; print_r(array_keys($person)); echo "</p>";

// array_values() - Return all the values of an array
echo "<p>Values of \$person: "; print_r(array_values($person)); echo "</p>";

// array_search() - Search an array for a given value and return the first corresponding key if successful
echo "<p>Key for 'Banana' in \$fruits: " . array_search("Banana", $fruits) . "</p>";

// array_unique() - Remove duplicate values from an array
$duplicates = ["red", "green", "red", "blue", "green"];
echo "<p>Original with duplicates: "; print_r($duplicates); echo "</p>";
$unique_colors = array_unique($duplicates);
echo "<p>Unique colors: "; print_r($unique_colors); echo "</p>";

?>