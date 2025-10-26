# 09 - File System Operations

This section covers how to interact with the file system using PHP, allowing you to read, write, create, delete, and manage files and directories.

## Concepts Covered:

1.  **Reading Files:**
    *   `file_get_contents()`: Reads an entire file into a string.
    *   `fopen()`, `fread()`, `fclose()`: For more granular control over file reading.
2.  **Writing to Files:**
    *   `file_put_contents()`: Writes a string to a file (overwrites by default).
    *   `file_put_contents()` with `FILE_APPEND`: Appends content to an existing file.
    *   `fopen()`, `fwrite()`, `fclose()`: For more granular control over file writing.
3.  **Checking File/Directory Existence:**
    *   `file_exists()`: Checks if a file or directory exists.
    *   `is_dir()`, `is_file()`: Checks if a path is a directory or a file.
4.  **Getting File Information:**
    *   `filesize()`: Returns the size of a file.
    *   `stat()`: Returns detailed information about a file.
5.  **Creating/Deleting Files:**
    *   `touch()`: Creates an empty file.
    *   `unlink()`: Deletes a file.
6.  **Creating/Deleting Directories:**
    *   `mkdir()`: Creates a directory.
    *   `rmdir()`: Deletes an empty directory.
7.  **Renaming/Moving Files and Directories:**
    *   `rename()`: Renames or moves a file or directory.
8.  **Listing Directory Contents:**
    *   `scandir()`: Returns an array of files and directories inside a specified path.

## `file_system_operations.php`

This file demonstrates:

*   Writing and appending content to a text file.
*   Reading the content of a file.
*   Checking if files and directories exist.
*   Getting the size of a file.
*   Creating and removing directories.
*   Renaming a file.
*   Deleting a file.
*   Listing the contents of a directory.

To view the output, place this file in your web server's document root and access it via your web browser (e.g., `http://localhost/php_curriculum/01_php_fundamentals/09_file_system_operations/file_system_operations.php`). You can observe the creation, modification, and deletion of files and directories in the same folder as the script.
