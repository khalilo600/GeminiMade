
# Building APIs with Django REST Framework

Django REST Framework (DRF) is a powerful and flexible toolkit for building Web APIs. It is a third-party package that you can install using pip:

```
pip install djangorestframework
```

Once you have installed DRF, you need to add it to your `INSTALLED_APPS` setting:

```python
INSTALLED_APPS = [
    ...
    'rest_framework',
]
```

Now you can start building APIs with DRF. Here’s an example of a simple API:

```python
from django.contrib.auth.models import User
from rest_framework import serializers, viewsets

# Serializers define the API representation.
class UserSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = User
        fields = ['url', 'username', 'email', 'is_staff']

# ViewSets define the view behavior.
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
```

This API will provide a list of users at `/users/` and a detail view for a single user at `/users/<id>/`.
