from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def phone_list(request):
    return HttpResponse("Telefonlar royxati: Samsung, Iphone, Xiaomi.")

def phone_detail(request):
    return HttpResponse("Tanlangan telefon: Samsung S24 Ultra")

