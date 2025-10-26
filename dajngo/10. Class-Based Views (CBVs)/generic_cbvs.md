
# Generic Class-Based Views

Django provides a set of generic class-based views that you can use to handle common web development tasks, such as displaying a list of objects or a detail page for a single object.

Here’s an example of how to use the `ListView` generic view to display a list of objects:

```python
from django.views.generic import ListView
from .models import Person

class PersonListView(ListView):
    model = Person
```

This view will render a template called `myapp/person_list.html` with a context variable called `object_list` that contains all of the `Person` objects.
