from django import forms
from .models import User
from .models import RideRequest, User


class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["phone", "hostel"]

class RideRequestForm(forms.ModelForm):
    class Meta:
        model = RideRequest
        fields = ["destination", "date", "time_slot"]
        widgets = {"date": forms.DateInput(attrs={"type": "date"})}

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = user

    def clean(self):
        data = super().clean()
        if RideRequest.objects.filter(
            student=self.user,
            destination=data.get("destination"),
            date=data.get("date"),
            time_slot=data.get("time_slot"),
            status="Waiting",
        ).exists():
            raise forms.ValidationError("You already have a waiting request for this trip.")
        return data