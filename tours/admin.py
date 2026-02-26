from django.contrib import admin
from .models import Destination, TourPackage, ItineraryDay

admin.site.register(Destination)
admin.site.register(ItineraryDay)

@admin.register(TourPackage)
class TourPackageAdmin(admin.ModelAdmin):
    # Columns to display in the main list
    list_display = ('title', 'destination', 'nights', 'days', 'original_price', 'is_featured', 'is_sold_out')
    
    # Add a filter sidebar
    list_filter = ('is_featured', 'is_sold_out', 'destination')
    
    # Add a search bar at the top
    search_fields = ('title', 'destination__name')
    
    # Allow editing these fields directly from the list view
    list_editable = ('original_price', 'is_featured', 'is_sold_out')