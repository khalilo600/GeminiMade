
# User Logout

To implement user logout, you can use the `logout` function from `django.contrib.auth`.

Here’s an example of a view that handles user logout:

```python
from django.contrib.auth import logout
from django.shortcuts import redirect

def logout_view(request):
    logout(request)
    return redirect('home')
```

This view simply logs the user out and redirects to the home page.
