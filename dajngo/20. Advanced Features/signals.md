
# Signals

Signals are a way to allow decoupled applications to get notified when actions occur elsewhere in the framework. In a nutshell, signals allow certain senders to notify a set of receivers that some action has taken place.

Here’s an example of how to use a signal:

```python
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import MyModel

@receiver(post_save, sender=MyModel)
def my_handler(sender, **kwargs):
    print("A MyModel instance was saved.")
```

This will register a handler that will be called every time a `MyModel` instance is saved.
