from django.urls import path
from .views import get_users, get_watchlist

urlpatterns = [
    path('get-users/', get_users),
    path('watch-list/', get_watchlist),
]