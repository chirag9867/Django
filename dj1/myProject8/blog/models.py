from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=20)
    age = models.IntegerField()
    Email = models.EmailField(unique=True)
    enrollment_date = models.DateField(auto_now_add=True)
    city = models.CharField(max_length=50,default='', blank=True)

    def __str__(self):
        return self.name

