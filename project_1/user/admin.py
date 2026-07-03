from django.contrib import admin

# Register your models here.

from .models import Customer, Order

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email', 'phone', 'balance', 'is_active']
    list_filter = ['is_active', 'birth_date']
    search_fields = ['full_name', 'email', 'phone']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['order_number', 'customer', 'total_price', 'status', 'is_paid']
    list_filter = ['status', 'is_paid', 'order_date']
    search_fields = ['order_number', 'customer__full_name']


# admin.site.register(Customer)
# admin.site.register(Order)