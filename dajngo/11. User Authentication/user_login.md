
# User Login

To implement user login, you can use the `AuthenticationForm` form.

Here’s an example of a view that handles user login:

```python
from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import render, redirect

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})
```

This view first checks if the request method is `POST`. If it is, it creates a new `AuthenticationForm` instance with the submitted data. It then calls the `is_valid()` method to validate the data. If the data is valid, it gets the user from the form and logs them in. It then redirects to the home page. If the request method is not `POST`, it creates a new empty `AuthenticationForm` instance.

Finally, it renders the `login.html` template with the form.
