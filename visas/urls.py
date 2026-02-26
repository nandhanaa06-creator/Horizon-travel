from django.urls import path
from . import views

urlpatterns = [
    path('', views.visa_list, name='visa_list'),
    path('country/<int:pk>/', views.visa_detail, name='visa_detail'),
    path('visas/uae/', views.uae_visas, name='uae_visas'),
    path('visas/golden-visa/', views.golden_visa, name='golden_visa'),
]