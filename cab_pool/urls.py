from django.urls import path
from . import views

urlpatterns = [
    path("profile/", views.profile, name="profile"),
    path("request/new/", views.new_request, name="new_request"),
    path("requests/", views.my_requests, name="my_requests"),
]