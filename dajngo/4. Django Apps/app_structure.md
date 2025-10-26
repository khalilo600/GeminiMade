
# App Structure

Here’s what the app structure looks like:

```
myapp/
    __init__.py
    admin.py
    apps.py
    migrations/
        __init__.py
    models.py
    tests.py
    views.py
```

*   `__init__.py`: An empty file that tells Python that this directory should be considered a Python package.
*   `admin.py`: This is where you register your models to be used in the Django admin.
*   `apps.py`: This is a configuration file for the app itself.
*   `migrations/`: This directory contains the database migrations for your app.
*   `models.py`: This is where you define your data models.
*   `tests.py`: This is where you write your tests.
*   `views.py`: This is where you write your views.
