
# Writing Templates

A template is a text file that contains the static parts of the desired HTML output as well as some special syntax describing how dynamic content will be inserted.

Here’s an example of a simple template:

```html
<!DOCTYPE html>
<html>
<head>
    <title>My Website</title>
</head>
<body>
    <h1>Hello, {{ name }}!</h1>
</body>
</html>
```

This template contains a variable `{{ name }}` that will be replaced with a value when the template is rendered.
