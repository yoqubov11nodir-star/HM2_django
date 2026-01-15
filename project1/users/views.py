from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def get_name(request):
    return HttpResponse('Vali')

def phone_number(requests):
    return HttpResponse('907895687')