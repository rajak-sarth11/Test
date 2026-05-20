from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse("HI Sarth this side")
# Create your views here.
