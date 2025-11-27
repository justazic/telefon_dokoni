from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def aksesuar_list(request):
    return HttpResponse("Aksesuarlar royxati: Chexol, Quloqchin, Zaretchik")

def aksesuar_detail(requst):
    return HttpResponse("Tanlangan aksesuar: AirPods Pro 2")

