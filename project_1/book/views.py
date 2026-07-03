from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

def get_books(request):
    return HttpResponse('Binafsha shulasi, Temir tovon, Savdogarlar ustozi')

def get_top_book(request):
    return HttpResponse('Binafsha shulasi2')

