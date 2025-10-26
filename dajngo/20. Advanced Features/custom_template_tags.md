
# Custom Template Tags

Django’s template language comes with a wide variety of built-in tags and filters. However, you may find that you need to create your own.

Here’s an example of a simple template tag:

```python
from django import template

register = template.Library()

@register.simple_tag
def my_tag():
    return "Hello, world!"
```

To use this tag in a template, you need to load it first:

```html
{% load my_tags %}

{% my_tag %}
```

This will output “Hello, world!”.
