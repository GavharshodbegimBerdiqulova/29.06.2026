from django.urls import path
from .views import get_books, get_top_book


urlpatterns = [
    path('get-book', get_books),
    path('top-book', get_top_book)
]

