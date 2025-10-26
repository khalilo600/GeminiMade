
# Running Migrations

Once you have defined your models, you need to tell Django to create the corresponding database tables. This is done using migrations.

First, you need to create a new migration file:

```
python manage.py makemigrations
```

This will create a new file in the `migrations` directory of your app. This file contains the Python code that will be executed to create the database tables for your models.

Next, you need to apply the migration to the database:

```
python manage.py migrate
```

This will run the migration and create the database tables.

You should run the `makemigrations` command every time you make changes to your models, and then run the `migrate` command to apply those changes to the database.
