from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .decorators import profile_required
from .forms import ProfileForm, RideRequestForm
from .models import RideRequest


@login_required
@profile_required

def profile(request):
    if request.method == "POST":
        form = ProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect("profile")
    else:
        form = ProfileForm(instance=request.user)
    return render(request, "cab_pool/profile.html", {"form": form})

def new_request(request):
    if request.method == "POST":
        form = RideRequestForm(request.POST, user=request.user)
        if form.is_valid():
            ride = form.save(commit=False)
            ride.student = request.user
            ride.save()
            messages.success(request, "Request added to the queue.")
            return redirect("my_requests")
    else:
        form = RideRequestForm(user=request.user)
    return render(request, "cab_pool/new_request.html", {"form": form})

def my_requests(request):
    rides = (
        RideRequest.objects.filter(student=request.user)
        .select_related("destination", "cab")
        .order_by("-created_at")
    )
    return render(request, "cab_pool/my_requests.html", {"rides": rides})
