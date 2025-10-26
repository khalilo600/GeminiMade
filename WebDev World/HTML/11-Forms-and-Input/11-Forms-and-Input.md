# 11 - Forms and Input

HTML forms are used to collect user input. The input is most often sent to a server for processing. Forms are a crucial part of interactive web applications.

## Basic Form Structure:

A form is defined with the `<form>` element. It contains various input elements like text fields, checkboxes, radio buttons, submit buttons, etc.

```html
<form action="/submit_form.php" method="post">
  <label for="fname">First name:</label><br>
  <input type="text" id="fname" name="fname"><br>
  <label for="lname">Last name:</label><br>
  <input type="text" id="lname" name="lname"><br><br>
  <input type="submit" value="Submit">
</form>
```

## Form Elements:

- `<form>`: Defines an HTML form for user input.
- `<input>`: The most used form element. It can be displayed in several ways, depending on the `type` attribute.
- `<label>`: Defines a label for an `<input>` element.
- `<textarea>`: Defines a multi-line input control (a text area).
- `<select>`: Defines a drop-down list.
- `<option>`: Defines an option in a drop-down list.
- `<button>`: Defines a clickable button.
- `<fieldset>`: Groups related elements in a form.
- `<legend>`: Defines a caption for the `<fieldset>` element.

## Input Types:

- `text`: Single-line text input.
- `password`: Password field.
- `submit`: A button for submitting the form.
- `radio`: Radio buttons (for selecting one of many choices).
- `checkbox`: Checkboxes (for selecting zero or more of many choices).
- `date`: A date picker.
- `email`: Email address input.
- `number`: Numeric input.

## What you will learn:

- How to create HTML forms to collect user data.
- Various input types and their uses.
- Structuring forms with `<label>`, `<fieldset>`, and `<legend>`.
- Understanding `action` and `method` attributes for form submission.

## Further Reading:

- [MDN Web Docs: HTML forms](https://developer.mozilla.org/en-US/docs/Web/HTML/Forms)
- [MDN Web Docs: <input>](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/input)