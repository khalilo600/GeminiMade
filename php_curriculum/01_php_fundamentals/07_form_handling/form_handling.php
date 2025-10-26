<?php
// form_handling.php

// Initialize variables to prevent undefined variable warnings
$name = $email = $message = "";
$nameErr = $emailErr = $messageErr = "";
$successMessage = "";

// Function to sanitize input data
function sanitize_input($data) {
    $data = trim($data);
    $data = stripslashes($data);
    $data = htmlspecialchars($data);
    return $data;
}

// Check if the form was submitted using POST method
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    // Validate Name
    if (empty($_POST["name"])) {
        $nameErr = "Name is required";
    } else {
        $name = sanitize_input($_POST["name"]);
        // Check if name only contains letters and whitespace
        if (!preg_match("/^[a-zA-Z-' ]*$/", $name)) {
            $nameErr = "Only letters and white space allowed";
        }
    }

    // Validate Email
    if (empty($_POST["email"])) {
        $emailErr = "Email is required";
    } else {
        $email = sanitize_input($_POST["email"]);
        // Check if e-mail address is well-formed
        if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
            $emailErr = "Invalid email format";
        }
    }

    // Validate Message
    if (empty($_POST["message"])) {
        $messageErr = "Message is required";
    } else {
        $message = sanitize_input($_POST["message"]);
    }

    // If no errors, process the form (e.g., save to DB, send email)
    if (empty($nameErr) && empty($emailErr) && empty($messageErr)) {
        $successMessage = "Thank you for your submission, $name!";
        // In a real application, you would save data to a database or send an email here.
        // For this example, we just display a success message.

        // Clear form fields after successful submission
        $name = $email = $message = "";
    }
}

?>

<!DOCTYPE html>
<html>
<head>
    <title>PHP Form Handling</title>
    <style>
        .error {color: #FF0000;}
        .success {color: #008000;}
        body { font-family: Arial, sans-serif; margin: 20px; }
        .container { max-width: 600px; margin: auto; padding: 20px; border: 1px solid #ccc; border-radius: 8px; }
        input[type="text"], textarea { width: 100%; padding: 8px; margin-bottom: 10px; border: 1px solid #ddd; border-radius: 4px; box-sizing: border-box; }
        input[type="submit"] { background-color: #4CAF50; color: white; padding: 10px 15px; border: none; border-radius: 4px; cursor: pointer; }
        input[type="submit"]:hover { background-color: #45a049; }
        label { display: block; margin-bottom: 5px; font-weight: bold; }
    </style>
</head>
<body>

<div class="container">
    <h1>Contact Form</h1>
    <p><span class="error">* required field</span></p>

    <?php if (!empty($successMessage)): ?>
        <p class="success"><?php echo $successMessage; ?></p>
    <?php endif; ?>

    <form method="post" action="<?php echo htmlspecialchars($_SERVER["PHP_SELF"]);?>">
        <label for="name">Name:</label>
        <input type="text" id="name" name="name" value="<?php echo $name;?>">
        <span class="error">* <?php echo $nameErr;?></span>
        <br><br>

        <label for="email">E-mail:</label>
        <input type="text" id="email" name="email" value="<?php echo $email;?>">
        <span class="error">* <?php echo $emailErr;?></span>
        <br><br>

        <label for="message">Message:</label>
        <textarea id="message" name="message" rows="5" cols="40"><?php echo $message;?></textarea>
        <span class="error">* <?php echo $messageErr;?></span>
        <br><br>

        <input type="submit" name="submit" value="Submit">
    </form>

    <h2>GET Method Example</h2>
    <p>Data sent via GET method is visible in the URL.</p>
    <form method="get" action="<?php echo htmlspecialchars($_SERVER["PHP_SELF"]);?>">
        <label for="get_name">Name (GET):</label>
        <input type="text" id="get_name" name="get_name">
        <input type="submit" value="Submit GET">
    </form>

    <?php
    if (isset($_GET["get_name"]) && !empty($_GET["get_name"])) {
        echo "<p>Hello, " . htmlspecialchars($_GET["get_name"]) . " (from GET)!</p>";
    }
    ?>
</div>

</body>
</html>