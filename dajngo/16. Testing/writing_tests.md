
# Writing Tests

Django provides a test framework that you can use to write unit tests and integration tests for your applications.

Here’s an example of a simple test:

```python
from django.test import TestCase
from .models import Person

class PersonTestCase(TestCase):
    def setUp(self):
        Person.objects.create(first_name="John", last_name="Lennon")

    def test_person_has_full_name(self):
        """Persons are correctly named"""
        john = Person.objects.get(first_name="John")
        self.assertEqual(john.first_name + ' ' + john.last_name, 'John Lennon')
```

To run the tests, you can use the `test` management command:

```
python manage.py test
```

This will run all of the tests in your project.
