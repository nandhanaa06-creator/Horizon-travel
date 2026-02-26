from django.urls import path
from . import views

urlpatterns = [
    path('', views.tour_list, name='tour_list'),
    path('<int:pk>/', views.tour_detail, name='tour_detail'), # Add this line!
    path('cruises/', views.cruise_packages, name='cruise_packages'),
    path('cruise-and-land/', views.cruise_land_packages, name='cruise_land_packages'),
    path('aroya-cruises/', views.aroya_cruise, name='aroya_cruise'),
    path('staycations-deals-dubai/', views.staycations_view, name='staycations'),
    path('about-us/', views.about_us_view, name='about'),

    # Main list (Show all)
    path('special-tours/', views.special_tours_list, name='special_tours_list'),
    
    # Filtered list (Show specific category)
    path('special-tours/category/<slug:category_slug>/', views.special_tours_list, name='special_tours_by_category'),
    
    # Individual Package Detail
    path('special-tours/<slug:slug>/', views.special_tour_detail, name='special_tour_detail'),

    
]