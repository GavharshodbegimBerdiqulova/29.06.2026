from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse


def get_users(request):
    return HttpResponse("All users")


def get_watchlist(request):
    return HttpResponse("User watch list")