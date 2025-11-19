from django.shortcuts import render
from django.http import HttpResponse
from django import template

def home(request):
    return render(request,'templates/index.html')
def hello(request):
    return HttpResponse(u'Привет, Мир!')

# Create your views here.
