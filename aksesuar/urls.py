from django.urls import path
from .views import aksesuar_list, aksesuar_detail

urlpatterns = [
    path('list/', aksesuar_list),
    path('detail/', aksesuar_detail),
]
