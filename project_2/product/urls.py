from django.urls import path
from .views import get_cars, get_top_car

urlpatterns = [
    path('get-cars/', get_cars),
    path('top-car/', get_top_car),
]