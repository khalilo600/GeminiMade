
# Rendering Data in Templates

To render a template with data, you need to use the `render` function from `django.shortcuts`.

Here’s an example of how to render a template with data:

```python
from django.shortcuts import render

def hello(request):
    return render(request, 'hello.html', {'name': 'World'})
```

This view will render the `hello.html` template with the `name` variable set to “World”. The output will be an `HttpResponse` object that contains the rendered HTML.
