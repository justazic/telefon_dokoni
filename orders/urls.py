from django.urls import path
from .views import order_list, order_status

urlpatterns = [
    path('list/', order_list),
    path('status/', order_status),
]
