from django.shortcuts import render


# Create your views here.

from django.http import HttpResponse

def hello(request):
    return HttpResponse("Assalomu Alekom Django")

def django(request):
    return HttpResponse("Bu online_shopping proekti!😎")

def admin_panel(request):
    return HttpResponse("Admin bolmga otingiz!")