from django.db import models

# Create your models here.

class Books(models.Model):
    title = models.CharField(max_length=100)
    desc = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    author = models.CharField(max_length=30)
    year = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)


    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Kitob'
        verbose_name_plural = "Kitoblar"
        ordering = ['-title']



class Review(models.Model):
    book = models.ForeignKey(Books, on_delete=models.CASCADE)
    reviewer_name = models.CharField(max_length=100)
    email = models.EmailField()
    rating = models.IntegerField()
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_published = models.BooleanField(default=True)


    def __str__(self):
        return self.reviewer_name

    class Meta:
        verbose_name = 'Mundarija'
        verbose_name_plural = "Mundarijalar"
        ordering = ['id']
    