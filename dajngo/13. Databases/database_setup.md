
# Database Setup

Django supports a number of different databases, including PostgreSQL, MySQL, and SQLite.

To configure the database for your project, you need to edit the `DATABASES` setting in your `settings.py` file.

Here’s an example of how to configure a PostgreSQL database:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'mydatabase',
        'USER': 'mydatabaseuser',
        'PASSWORD': 'mypassword',
        'HOST': '127.0.0.1',
        'PORT': '5432',
    }
}
```

You will need to install the appropriate database adapter for your database. For example, to use PostgreSQL, you will need to install the `psycopg2` package:

```
pip install psycopg2
```
