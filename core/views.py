from django.shortcuts import render
from tours.models import TourPackage
from activities.models import Activity
from .models import HeroSlide, Testimonial

# 1. IMPORT YOUR EXISTING COUNTRY MODEL HERE
from visas.models import Country 

def home(request):
    featured_tours = TourPackage.objects.filter(is_featured=True)[:3]
    featured_activities = Activity.objects.filter(is_featured=True)[:4]
    
    hero_slides = HeroSlide.objects.filter(is_active=True)
    testimonials = Testimonial.objects.filter(is_published=True)
    
    # 2. GRAB ALL COUNTRIES (Removed the is_active filter)
    visa_countries = Country.objects.all() 
    
    context = {
        'featured_tours': featured_tours,
        'featured_activities': featured_activities,
        'hero_slides': hero_slides,
        'testimonials': testimonials,
        'visa_countries': visa_countries,
    }
    return render(request, 'home.html', context)
# core/views.py



def hotels(request):
    return render(request, 'core/hotels.html')

def attestation(request):
    return render(request, 'core/attestation.html')

# core/views.py

