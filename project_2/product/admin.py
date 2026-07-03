from django.contrib import admin

# Register your models here.

from .models import Car, CarCategory


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = [
        'brand',
        'model',
        'year',
        'price',
        'is_available'
    ]
    list_filter = [
        'brand',
        'year',
        'is_available'
    ]
    search_fields = [
        'brand',
        'model',
        'color'
    ]


@admin.register(CarCategory)
class CarCategoryAdmin(admin.ModelAdmin):
    list_display = [
        'name',
        'country',
        'car_count',
        'average_price',
        'is_active'
    ]
    list_filter = [
        'country',
        'is_active'
    ]
    search_fields = [
        'name',
        'description',
        'country'
    ]


