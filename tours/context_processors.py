# tours/context_processors.py
from .models import TourCategory

def special_tour_categories(request):
    # This grabs all categories and makes them available to every HTML file globally
    return {
        'dropdown_categories': TourCategory.objects.all()
    }