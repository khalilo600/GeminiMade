
# User Registration

Django provides a built-in user authentication system that you can use to handle user registration, login, and logout.

To implement user registration, you can use the `UserCreationForm` form.

Here’s an example of a view that handles user registration:

```python
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})
```

This view first checks if the request method is `POST`. If it is, it creates a new `UserCreationForm` instance with the submitted data. It then calls the `is_valid()` method to validate the data. If the data is valid, it saves the new user and redirects to the login page. If the request method is not `POST`, it creates a new empty `UserCreationForm` instance.

Finally, it renders the `register.html` template with the form.
