
# Defining Models

In Django, a model is the single, definitive source of information about your data. It contains the essential fields and behaviors of the data you’re storing. Each model maps to a single database table.

Here’s an example of a simple model:

```python
from django.db import models

class Person(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
```

This model defines a `Person` object with two fields: `first_name` and `last_name`.

Each field is specified as a class attribute, and each attribute maps to a database column.

The `Person` model above would create a database table like this:

```sql
CREATE TABLE myapp_person (
    "id" serial NOT NULL PRIMARY KEY,
    "first_name" varchar(30) NOT NULL,
    "last_name" varchar(30) NOT NULL
);
```
