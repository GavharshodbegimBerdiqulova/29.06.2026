from django.contrib import admin

# Register your models here.

from .models import Books, Review

@admin.register(Books)
class BooksAdmin(admin.ModelAdmin):
    list_display = ['title', 'author']
    list_filter = ['author', 'is_active']
    search_fields = ['title', 'desc']


class ReviewAdmin(admin.ModelAdmin):
    list_display = ['book', 'rating']
    list_filter = ['comment', 'is_published']
    search_fields = ['book', 'cooment']



# admin.site.register(Books)
admin.site.register(Review)