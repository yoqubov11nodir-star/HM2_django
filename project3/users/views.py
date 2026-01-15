from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def get_name2(request):
    return HttpResponse('Johongir')

def phone_number2(requests):
    return HttpResponse('986397854')