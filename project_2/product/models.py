from django.db import models

# Create your models here.

from django.db import models


class Car(models.Model):
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    color = models.CharField(max_length=50)
    year = models.IntegerField()
    price = models.DecimalField(max_digits=12, decimal_places=2)
    mileage = models.IntegerField()
    is_available = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Car"
        verbose_name_plural = "Cars"
        ordering = ["brand"]

    def __str__(self):
        return f"{self.brand} {self.model}"


class CarCategory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    country = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    car_count = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    average_price = models.DecimalField(max_digits=12, decimal_places=2)

    class Meta:
        verbose_name = "Car Category"
        verbose_name_plural = "Car Categories"
        ordering = ["name"]

    def __str__(self):
        return self.name


        