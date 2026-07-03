from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse


def get_movies(request):
    return HttpResponse("All movies")


def get_top_movies(request):
    return HttpResponse("Top movies")