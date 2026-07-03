from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import User, Subscription


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = [
        "full_name",
        "username",
        "email",
        "phone",
        "is_active",
    ]
    list_filter = [
        "is_active",
        "join_date",
    ]
    search_fields = [
        "full_name",
        "username",
        "email",
    ]


@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = [
        "user",
        "plan_name",
        "price",
        "status",
        "is_paid",
    ]
    list_filter = [
        "status",
        "is_paid",
    ]
    search_fields = [
        "user__full_name",
        "plan_name",
    ]
    