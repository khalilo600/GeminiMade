
# Mapping URLs to Views

To make a view available at a particular URL, you need to map it in the `urls.py` file of your project.

Here’s an example of how to map a URL to a view:

```python
from django.urls import path
from . import views

urlpatterns = [
    path('hello/', views.hello, name='hello'),
]
```

This will map the `/hello/` URL to the `hello` view. You can now visit http://127.0.0.1:8000/hello/ in your web browser to see the output of the `hello` view.
