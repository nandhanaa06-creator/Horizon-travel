from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Authentication & Dashboard Home
    path('login/', auth_views.LoginView.as_view(template_name='dashboard/login.html'), name='dashboard_login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='dashboard_logout'),
    path('', views.dashboard_home, name='dashboard_home'),
    
    # Tours Management
    path('tours/', views.manage_tours, name='manage_tours'),
    path('tours/add/', views.add_tour, name='add_tour'),
    path('tours/edit/<int:pk>/', views.edit_tour, name='edit_tour'),
    path('tours/delete/<int:pk>/', views.delete_tour, name='delete_tour'),

    # Visas Management
    path('visas/', views.manage_visas, name='manage_visas'),
    path('visas/add/', views.add_visa, name='add_visa'),
    path('visas/edit/<int:pk>/', views.edit_visa, name='edit_visa'),
    path('visas/delete/<int:pk>/', views.delete_visa, name='delete_visa'),

    # Customer Leads
    path('leads/', views.customer_leads, name='customer_leads'),
    path('leads/status/<int:pk>/', views.toggle_lead_status, name='toggle_lead_status'),
    path('leads/delete/<int:pk>/', views.delete_lead, name='delete_lead'),

    # Cruise Management
    path('manage-cruises/', views.manage_cruises, name='manage_cruises'),
    path('manage-cruises/add/<str:cruise_type>/', views.add_specific_cruise, name='add_specific_cruise'),

    # Staycations Management
    path('manage-staycations/', views.manage_staycations, name='manage_staycations'),
    path('manage-staycations/add/', views.add_staycation, name='add_staycation'),

    # Content Management (About Us)
    path('manage-about/', views.manage_about_us, name='manage_about'),

    # Attractions Management (NEW)
    path('manage-attractions/', views.manage_attractions, name='manage_attractions'),
    path('manage-attractions/add/', views.add_attraction, name='add_attraction'),
    path('manage-attractions/edit/<int:pk>/', views.edit_attraction, name='edit_attraction'),
    path('manage-attractions/delete/<int:pk>/', views.delete_attraction, name='delete_attraction'),
    path('manage-attractions/tickets/add/', views.add_attraction_ticket, name='add_attraction_ticket'),
    path('manage-attractions/tickets/edit/<int:pk>/', views.edit_attraction_ticket, name='edit_attraction_ticket'),
    path('manage-attractions/tickets/delete/<int:pk>/', views.delete_attraction_ticket, name='delete_attraction_ticket'),

    path('manage-categories/', views.manage_categories, name='manage_categories'),
    path('add-category/', views.add_tour_category, name='add_tour_category'),
    # dashboard/urls.py
    path('special-tours/', views.manage_special_tours, name='manage_special_tours'),
    path('special-tours/add/', views.add_special_tour, name='add_special_tour'),
]