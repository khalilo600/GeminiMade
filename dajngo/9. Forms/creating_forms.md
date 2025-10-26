
# Creating Forms

In Django, a form is a class that inherits from `django.forms.Form`. A form class defines the fields of the form, their validation rules, and their widgets.

Here’s an example of a simple form:

```python
from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    message = forms.CharField(widget=forms.Textarea)
```

This form has three fields: `name`, `email`, and `message`.
