
# Creating a New Django Project

Once you have Django installed, you can create a new project by running the following command:

```
django-admin startproject myproject
```

This will create a new directory called `myproject` that contains the basic structure of a Django project.

Here’s what the project structure looks like:

```
myproject/
    manage.py
    myproject/
        __init__.py
        settings.py
        urls.py
        asgi.py
        wsgi.py
```

*   `manage.py`: A command-line utility that lets you interact with your Django project in various ways.
*   `myproject/`: The actual Python package for your project.
*   `myproject/__init__.py`: An empty file that tells Python that this directory should be considered a Python package.
*   `myproject/settings.py`: Settings and configuration for your Django project.
*   `myproject/urls.py`: The URL declarations for your Django project; a “table of contents” of your Django-powered site.
*   `myproject/asgi.py`: An entry-point for ASGI-compatible web servers to serve your project.
*   `myproject/wsgi.py`: An entry-point for WSGI-compatible web servers to serve your project.
