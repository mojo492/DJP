from django.urls import path
from .views import  appointments_list

urlpatterns = [
    path('', appointments_list, name='appointments_list'),
]
