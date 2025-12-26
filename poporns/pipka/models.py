from django.db import models

class Person(models.Model):
    name = models.CharField(max_length=20)
    email = models.EmailField(max_length=254)
    age = models.IntegerField()
