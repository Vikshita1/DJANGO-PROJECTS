from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=80)
    age = models.IntegerField()
    dob = models.DateField()
    marks = models.IntegerField()
    place = models.CharField(max_length=90)
    email = models.EmailField()

    def __str__(self):
        return self.name