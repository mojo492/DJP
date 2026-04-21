from django.urls import path
from .views import dashboard_home, dashboard_ai_hospital

urlpatterns = [
    path('', dashboard_home),
    path('ai/', dashboard_ai_hospital),
]