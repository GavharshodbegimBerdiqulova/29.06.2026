from django.urls import path
from .views import get_movies, get_top_movies

urlpatterns = [
    path('get-movies/', get_movies),
    path('top-movies/', get_top_movies),
]