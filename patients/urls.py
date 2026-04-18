from django.urls import path
from . import views

urlpatterns = [
    path('', views.patient_list, name='patient_list'),
    path('delete/<int:id>/', views.patient_delete, name='patient_delete'),
    path('<int:id>/edit/', views.patient_edit, name='patient_edit'),
    path('create/', views.patient_create, name='patient_create')
] 