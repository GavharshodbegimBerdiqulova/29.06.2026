from django.urls import path
from .views import get_users, get_top_user


urlpatterns = [
    path('get_users/', get_users),
    path('get_top_user', get_top_user)
]
