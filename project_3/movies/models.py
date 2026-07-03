from django.db import models

# Create your models here.


class Genre(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    country = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    movie_count = models.IntegerField(default=0)
    average_rating = models.FloatField()

    class Meta:
        verbose_name = "Genre"
        verbose_name_plural = "Genres"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Movie(models.Model):
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    title = models.CharField(max_length=150)
    director = models.CharField(max_length=100)
    release_year = models.IntegerField()
    duration = models.IntegerField()
    rating = models.FloatField()
    is_available = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Movie"
        verbose_name_plural = "Movies"
        ordering = ["title"]

    def __str__(self):
        return self.title

