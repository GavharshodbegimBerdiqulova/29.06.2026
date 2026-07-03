from django.urls import path
from .views import get_customers, get_top_customer

urlpatterns = [
    path('get-customers/', get_customers),
    path('top-customer/', get_top_customer),
]