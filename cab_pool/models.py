from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import date


class User(AbstractUser):
    phone = models.CharField(max_length=15, blank = True, default="")
    hostel = models.CharField(max_length=25, blank= True, default="")
    joining_year = models.PositiveIntegerField(null=True, blank=True)
    def year_of_study(self):
        today = timezone.localdate()
        if today.month >= 8:
            start = today.year
        else:
            start = today.year - 1
        return start - self.joining_year + 1

    def has_profile(self):
        return True if (self.phone and self.hostel) else False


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
    def clean(self):
        if self.pk is None and isinstance(self.date, date) and self.date < timezone.localdate():
            raise ValidationError({"date": "Date can't be in the past."})

    class Meta:
        permissions = [
            ("coordinate", "Can use the coordinator panel"),
        ]

    
class RideRequest(models.Model):
    student = models.ForeignKey(User,on_delete=models.CASCADE)
    destination = models.ForeignKey(Destination, on_delete=models.PROTECT)
    date = models.DateField()
    time_slot = models.CharField(max_length=20, choices=[('Morning','Morning'),('Afternoon','Afternoon'),('Evening','Evening'),('Night','Night')])
    status = models.CharField(max_length=20, choices = [('Waiting','Waiting'),('Assigned','Assigned'),('Cancelled','Cancelled')], default='Waiting')
    created_at = models.DateTimeField(auto_now_add=True)
    cab = models.ForeignKey(Cab,null = True, blank=True,on_delete=models.PROTECT)
    def queue_position(self):
        same_trip = RideRequest.objects.filter(
            destination=self.destination,
            date=self.date,
            time_slot=self.time_slot,
            status="Waiting",
        )
        year = self.student.joining_year
        ahead = same_trip.filter(
            models.Q(student__joining_year__lt=year)
            | models.Q(student__joining_year=year, created_at__lt=self.created_at)
            | models.Q(student__joining_year=year, created_at=self.created_at, id__lt=self.id)
        ).count()
        return ahead + 1, same_trip.count()
    
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["student", "destination", "date", "time_slot"],
                condition=models.Q(status = "Waiting"),
                name="one_waiting_request_per_trip",
            )
        ]

    def clean(self):
            if self.pk is None and isinstance(self.date, date) and self.date < timezone.localdate():
                raise ValidationError({"date": "Date can't be in the past."})