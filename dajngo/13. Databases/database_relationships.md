
# Database Relationships

Django provides three types of relationships between models:

*   **One-to-one:** A one-to-one relationship is defined using the `OneToOneField` field. This is used when a single instance of a model is related to a single instance of another model.
*   **One-to-many:** A one-to-many relationship is defined using the `ForeignKey` field. This is used when a single instance of a model is related to multiple instances of another model.
*   **Many-to-many:** A many-to-many relationship is defined using the `ManyToManyField` field. This is used when multiple instances of a model are related to multiple instances of another model.

Here’s an example of how to define a one-to-many relationship:

```python
from django.db import models

class Reporter(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    email = models.EmailField()

class Article(models.Model):
    headline = models.CharField(max_length=100)
    pub_date = models.DateField()
    reporter = models.ForeignKey(Reporter, on_delete=models.CASCADE)
```

In this example, an `Article` has a one-to-many relationship with a `Reporter`. This means that a single `Reporter` can have multiple `Article`s, but each `Article` can only have one `Reporter`.
