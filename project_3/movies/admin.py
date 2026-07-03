from django.contrib import admin

# Register your models here.
from .models import Genre, Movie


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = [
        "name",
        "country",
        "movie_count",
        "average_rating",
        "is_active",
    ]
    list_filter = [
        "country",
        "is_active",
    ]
    search_fields = [
        "name",
        "description",
    ]


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = [
        "title",
        "genre",
        "director",
        "release_year",
        "rating",
        "is_available",
    ]
    list_filter = [
        "genre",
        "release_year",
        "is_available",
    ]
    search_fields = [
        "title",
        "director",
        "genre__name",
    ]