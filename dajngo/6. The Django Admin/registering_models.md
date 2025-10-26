
# Registering Models

To make your models available in the Django admin, you need to register them in the `admin.py` file of your app.

Here’s an example of how to register a model:

```python
from django.contrib import admin
from .models import Person

admin.site.register(Person)
```

This will make the `Person` model available in the Django admin. You can now create, edit, and delete `Person` objects in the admin.
