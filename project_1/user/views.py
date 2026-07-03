from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def get_users(request):
    return HttpResponse('Ali Aliyev, Vali Valiyev, Soli Soliyev')

def get_top_user(request):
    return HttpResponse('Ali Aliyev')

