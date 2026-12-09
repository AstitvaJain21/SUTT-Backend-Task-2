from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class User(AbstractUser):
    pass

class Destination(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Cab(models.Model):
    driver_name = models.CharField(max_length=100)
    driver_phone = models.CharField(max_length=15)
    destination = models.ForeignKey(Destination, on_delete=models.PROTECT)
    time_slot = models.CharField(max_length=20, choices=[('Morning','Morning'),('Afternoon','Afternoon'),('Evening','Evening'),('Night','Night')])
    seats = models.PositiveIntegerField()
    number = models.CharField(max_length=100)
    date = models.DateField()
    fare = models.DecimalField()
    status = models.CharField(max_length=20, choices = [('Open','Open'),('Dispatched','Dispatched')], default='Open')