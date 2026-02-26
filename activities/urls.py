from django.urls import path
from . import views

urlpatterns = [
    path('', views.activity_list, name='activity_list'),
    path('<slug:slug>/', views.attraction_detail, name='attraction_detail'),
]