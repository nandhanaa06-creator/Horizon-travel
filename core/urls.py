from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('services/hotels/', views.hotels, name='hotels'),
    path('services/attestation/', views.attestation, name='attestation'),
 
]