from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    city = models.CharField(max_length=100, default=None, blank=True)

    def __str__(self):
        return self.name

class Profile(models.Model):
    bio = models.TextField()
    location = models.CharField(max_length=100)
    birthDate = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.location
