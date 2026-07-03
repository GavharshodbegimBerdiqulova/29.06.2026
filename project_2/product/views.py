from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def get_cars(request):
    return HttpResponse("All cars")

def get_top_car(request):
    return HttpResponse("Top car")