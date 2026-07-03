from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse


def get_customers(request):
    return HttpResponse("All customers")


def get_top_customer(request):
    return HttpResponse("Top customer")

    