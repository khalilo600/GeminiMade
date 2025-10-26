
# Managing Static Files

Static files are the CSS, JavaScript, and images that you use in your web applications. Django provides a `django.contrib.staticfiles` app to help you manage them.

Here’s how to configure `django.contrib.staticfiles`:

1.  Make sure `django.contrib.staticfiles` is included in your `INSTALLED_APPS` setting.

2.  In your `settings.py` file, define the `STATIC_URL` setting:

    ```python
    STATIC_URL = '/static/'
    ```

3.  In your templates, use the `static` template tag to build the URL for the given relative path using the configured `STATICFILES_STORAGE`.

    ```html
    {% load static %}
    <img src="{% static 'my_app/example.jpg' %}" alt="My image">
    ```

4.  Store your static files in a folder called `static` in your app. For example, `my_app/static/my_app/example.jpg`.

During development, if you use `django.contrib.staticfiles`, the development server will automatically serve the static files. In production, you need to run the `collectstatic` management command to collect the static files into a single directory.
