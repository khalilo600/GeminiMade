
# Creating Views

In Django, a view is a Python function or class that receives a web request and returns a web response. The response can be the HTML contents of a Web page, or a redirect, or a 404 error, or an XML document, or an image . . . or anything, really. The view itself contains whatever arbitrary logic is necessary to return that response.

Here’s an example of a simple view:

```python
from django.http import HttpResponse

def hello(request):
    return HttpResponse("Hello, world!")
```

This view returns an `HttpResponse` object that contains the text “Hello, world!”.
