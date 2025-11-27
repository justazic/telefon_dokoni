from django.urls import path
from .views import phone_list,phone_detail

urlpatterns = [
    path("list/", phone_list),
    path("detail/", phone_detail),
]