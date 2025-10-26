<?php
// file_system_operations.php

echo "<h1>PHP File System Operations</h1>";

$filename = "my_file.txt";
$directory = "my_directory";
$new_filename = "renamed_file.txt";

echo "<h2>1. Writing to a File (file_put_contents)</h2>";
$content_to_write = "Hello, this is some content written to a file.\n";
$content_to_write .= "This is the second line.\n";

if (file_put_contents($filename, $content_to_write) !== false) {
    echo "<p>Successfully wrote to '$filename'.</p>";
} else {
    echo "<p style=\"color: red;\">Error writing to '$filename'.</p>";
}

echo "<h2>2. Appending to a File (file_put_contents with FILE_APPEND)</h2>";
$append_content = "This line was appended.\n";

if (file_put_contents($filename, $append_content, FILE_APPEND) !== false) {
    echo "<p>Successfully appended to '$filename'.</p>";
} else {
    echo "<p style=\"color: red;\">Error appending to '$filename'.</p>";
}

echo "<h2>3. Reading from a File (file_get_contents)</h2>";
if (file_exists($filename)) {
    $read_content = file_get_contents($filename);
    if ($read_content !== false) {
        echo "<h3>Content of '$filename':</h3>";
        echo "<pre>" . htmlspecialchars($read_content) . "</pre>";
    } else {
        echo "<p style=\"color: red;\">Error reading from '$filename'.</p>";
    }
} else {
    echo "<p style=\"color: red;\">File '$filename' does not exist.</p>";
}

echo "<h2>4. Checking File Existence (file_exists)</h2>";
if (file_exists($filename)) {
    echo "<p>File '$filename' exists.</p>";
} else {
    echo "<p>File '$filename' does not exist.</p>";
}

echo "<h2>5. Getting File Size (filesize)</h2>";
if (file_exists($filename)) {
    echo "<p>Size of '$filename': " . filesize($filename) . " bytes.</p>";
}

echo "<h2>6. Creating a Directory (mkdir)</h2>";
if (!file_exists($directory)) {
    if (mkdir($directory)) {
        echo "<p>Directory '$directory' created successfully.</p>";
    } else {
        echo "<p style=\"color: red;\">Error creating directory '$directory'.</p>";
    }
} else {
    echo "<p>Directory '$directory' already exists.</p>";
}

echo "<h2>7. Listing Directory Contents (scandir)</h2>";
if (file_exists($directory) && is_dir($directory)) {
    $contents = scandir($directory);
    echo "<h3>Contents of '$directory':</h3>";
    echo "<ul>";
    foreach ($contents as $item) {
        echo "<li>" . htmlspecialchars($item) . "</li>";
    }
    echo "</ul>";
} else {
    echo "<p style=\"color: red;\">Directory '$directory' does not exist or is not a directory.</p>";
}

echo "<h2>8. Renaming/Moving a File (rename)</h2>";
if (file_exists($filename)) {
    if (rename($filename, $new_filename)) {
        echo "<p>File '$filename' renamed to '$new_filename'.</p>";
    } else {
        echo "<p style=\"color: red;\">Error renaming '$filename'.</p>";
    }
} else {
    echo "<p>File '$filename' does not exist to be renamed.</p>";
}

echo "<h2>9. Deleting a File (unlink)</h2>";
// To avoid deleting immediately, we'll create a temporary file for deletion
$temp_delete_file = "temp_delete.txt";
file_put_contents($temp_delete_file, "This file will be deleted.");

if (file_exists($temp_delete_file)) {
    if (unlink($temp_delete_file)) {
        echo "<p>File '$temp_delete_file' deleted successfully.</p>";
    } else {
        echo "<p style=\"color: red;\">Error deleting '$temp_delete_file'.</p>";
    }
} else {
    echo "<p>File '$temp_delete_file' does not exist to be deleted.</p>";
}

echo "<h2>10. Removing a Directory (rmdir)</h2>";
// To remove a directory, it must be empty.
// Let's create a temporary empty directory for this.
$temp_empty_dir = "temp_empty_dir";
if (!file_exists($temp_empty_dir)) {
    mkdir($temp_empty_dir);
    echo "<p>Temporary empty directory '$temp_empty_dir' created.</p>";
}

if (file_exists($temp_empty_dir) && is_dir($temp_empty_dir)) {
    if (rmdir($temp_empty_dir)) {
        echo "<p>Directory '$temp_empty_dir' removed successfully.</p>";
    } else {
        echo "<p style=\"color: red;\">Error removing directory '$temp_empty_dir'. (Must be empty)</p>";
    }
} else {
    echo "<p>Directory '$temp_empty_dir' does not exist to be removed.</p>";
}

?>
