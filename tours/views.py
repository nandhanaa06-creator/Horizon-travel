from django.shortcuts import render, get_object_or_404
from .models import TourPackage, AboutUs

def tour_list(request):
    # Now strictly filters for holidays and EID packages, matching your dashboard!
    tours = TourPackage.objects.filter(category__in=['holiday', 'eid']).order_by('-id')
    context = {'tours': tours}
    return render(request, 'tours/tour_list.html', context)

def tour_detail(request, pk):
    tour = get_object_or_404(TourPackage, pk=pk)
    context = {'tour': tour}
    return render(request, 'tours/tour_detail.html', context)

def cruise_packages(request):
    packages = TourPackage.objects.filter(category='cruise').order_by('-id')
    return render(request, 'tours/cruise_packages.html', {'packages': packages})

def cruise_land_packages(request):
    packages = TourPackage.objects.filter(category='cruise_land').order_by('-id')
    return render(request, 'tours/cruise_land_packages.html', {'packages': packages})

def aroya_cruise(request):
    packages = TourPackage.objects.filter(category='aroya').order_by('-id')
    return render(request, 'tours/aroya_cruise.html', {'packages': packages})

def staycations_view(request):
    staycations = TourPackage.objects.filter(category='staycation').order_by('-id')
    return render(request, 'tours/staycations.html', {'staycations': staycations})

def about_us_view(request):
    about = AboutUs.objects.first() 
    return render(request, 'tours/about.html', {'about': about})
# tours/views.py
from django.shortcuts import render, get_object_or_404
from .models import SpecialTour

# 1. The function for the main list of all special tours
# tours/views.py
from django.shortcuts import render, get_object_or_404
from .models import SpecialTour, TourCategory

def special_tours_list(request, category_slug=None):
    category = None
    tours = SpecialTour.objects.all().order_by('-created_at')
    
    # If a category slug is provided, filter the tours
    if category_slug:
        category = get_object_or_404(TourCategory, slug=category_slug)
        tours = tours.filter(category=category)
        
    return render(request, 'tours/special_tours_list.html', {
        'category': category,
        'tours': tours
    })

# 2. The function for the detailed inside page of a single tour
def special_tour_detail(request, slug):
    tour = get_object_or_404(SpecialTour, slug=slug)
    return render(request, 'tours/special_tour_detail.html', {'tour': tour})



