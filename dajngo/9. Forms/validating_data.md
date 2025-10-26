
# Validating Data

When you call the `is_valid()` method on a form, Django runs a series of validation checks on the form data. If the data is valid, the `is_valid()` method returns `True` and the cleaned data is available in the `cleaned_data` attribute.

Here’s an example of how to access the cleaned data:

```python
if form.is_valid():
    name = form.cleaned_data['name']
    email = form.cleaned_data['email']
    message = form.cleaned_data['message']
```

If the data is not valid, the `is_valid()` method returns `False` and the errors are available in the `errors` attribute.
