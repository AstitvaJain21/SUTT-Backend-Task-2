from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Destination, Cab, RideRequest

@admin.action(description="Cancel selected waiting requests")
def cancel_requests(modeladmin, request, queryset):
    queryset.filter(status="Waiting").update(status="Cancelled")

@admin.register(User)
class CabUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("CabPool", {"fields": ("joining_year",)}),
    )
    list_display = ["email", "joining_year", "is_staff", "phone", "hostel"]

admin.site.register(Destination)

@admin.register(RideRequest)
class RideRequestAdmin(admin.ModelAdmin):
    list_display = ["student","destination","status","cab","date","time_slot","created_at"]
    list_filter = ["destination","status","date","time_slot"]
    search_fields = ["student__email"]
    actions = [cancel_requests]

@admin.register(Cab)
class CabAdmin(admin.ModelAdmin):
    list_display = ["driver_name","destination","time_slot","seats","date","fare","status","number"]
    list_filter = ["destination","date","time_slot","status"]