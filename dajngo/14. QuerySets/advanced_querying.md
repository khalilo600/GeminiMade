
# Advanced Querying

A QuerySet is a collection of data from a database. A QuerySet is built up out of a set of filters. The filters narrow down the query results to match the filter parameters.

Here are some of the most common QuerySet methods:

*   `filter()`: Returns a new QuerySet containing objects that match the given lookup parameters.
*   `exclude()`: Returns a new QuerySet containing objects that do not match the given lookup parameters.
*   `order_by()`: Returns a new QuerySet with the results ordered by the given field.
*   `get()`: Returns the single object that matches the given lookup parameters. This method raises a `DoesNotExist` exception if no object is found, and a `MultipleObjectsReturned` exception if more than one object is found.

Here’s an example of how to use these methods:

```python
from .models import Person

# Get all people
people = Person.objects.all()

# Get all people with the last name “Lennon”
people = Person.objects.filter(last_name='Lennon')

# Get all people who are not named “John”
people = Person.objects.exclude(first_name='John')

# Get all people ordered by their first name
people = Person.objects.order_by('first_name')

# Get the single person with the first name “John” and the last name “Lennon”
person = Person.objects.get(first_name='John', last_name='Lennon')
```
