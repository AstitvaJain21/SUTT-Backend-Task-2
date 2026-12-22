from functools import wraps

from django.contrib import messages
from django.shortcuts import redirect


def profile_required(view):
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        if request.user.joining_year is None:
            messages.error(request, "Only BITS student accounts can request rides.")
            return redirect("my_requests")
        if not request.user.has_profile():
            messages.info(request, "Please add your phone and hostel first.")
            return redirect("profile")
        
        return view(request, *args, **kwargs)
    return wrapper