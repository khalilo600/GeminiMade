# 18 - Advanced Forms

Building upon the basics of HTML forms, this module delves into more advanced features and techniques to create robust, user-friendly, and accessible forms. We will explore new input types, attributes for enhanced validation, and methods for better user experience.

## New HTML5 Input Types:

HTML5 introduced several new input types that provide specialized input controls and built-in validation:

- `color`: A color picker.
- `range`: A slider control for numerical input within a specified range.
- `tel`: For telephone numbers.
- `url`: For web addresses.
- `search`: For search fields.
- `datetime-local`: For date and time input (without timezone).
- `month`: For month and year input.
- `week`: For week and year input.

## New Form Attributes:

- `placeholder`: Provides a hint to the user of what can be entered in the field.
- `required`: Specifies that an input field must be filled out before submitting the form.
- `autofocus`: Specifies that an input field should automatically get focus when the page loads.
- `pattern`: Specifies a regular expression that the input's value must match.
- `min`, `max`, `step`: For numerical and date/time inputs, define the minimum, maximum, and step values.
- `list`: Specifies the `id` of a `<datalist>` element, which contains a list of pre-defined options for the input field.

## Example (Advanced Input Types and Attributes):

```html
<form>
  <label for="favcolor">Select your favorite color:</label>
  <input type="color" id="favcolor" name="favcolor" value="#ff0000"><br><br>

  <label for="vol">Volume (0-100):</label>
  <input type="range" id="vol" name="vol" min="0" max="100" value="50"><br><br>

  <label for="phone">Enter your phone number:</label>
  <input type="tel" id="phone" name="phone" pattern="[0-9]{3}-[0-9]{2}-[0-9]{3}" placeholder="123-45-678" required><br><br>

  <label for="browser">Choose your browser from the list:</label>
  <input list="browsers" name="browser" id="browser">
  <datalist id="browsers">
    <option value="Edge">
    <option value="Firefox">
    <option value="Chrome">
    <option value="Opera">
    <option value="Safari">
  </datalist><br><br>

  <input type="submit" value="Submit">
</form>
```

## What you will learn:

- Exploring new HTML5 input types for specialized data entry.
- Utilizing advanced form attributes for client-side validation and improved UX.
- Implementing `<datalist>` for providing suggestions to users.
- Understanding the importance of `pattern` attribute for custom validation.

## Further Reading:

- [MDN Web Docs: HTML form input types](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/input#Form_input_types)
- [MDN Web Docs: HTML form attributes](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/input#Attributes)