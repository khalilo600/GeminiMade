
# Handling Form Submissions

To handle a form submission, you need to create a view that processes the form data.

Here’s an example of a view that handles a form submission:

```python
from django.shortcuts import render
from .forms import ContactForm

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Process the form data
            pass
    else:
        form = ContactForm()

    return render(request, 'contact.html', {'form': form})
```

This view first checks if the request method is `POST`. If it is, it creates a new `ContactForm` instance with the submitted data. It then calls the `is_valid()` method to validate the data. If the data is valid, it processes the data. If the request method is not `POST`, it creates a new empty `ContactForm` instance.

Finally, it renders the `contact.html` template with the form.
