from django.db import models

# Create your models here.

from django.db import models

class WomanUser(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    qualification = models.CharField(max_length=50)
    skills = models.CharField(max_length=200)
    location = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.name
