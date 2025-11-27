from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def order_list(request):
    return HttpResponse("Buyurtmalar royxati: #1234, #4321, # 1122, # 1212")

def order_status(request):
    return HttpResponse("Buyurtma #1234 holati: yetkazilmoqda")

