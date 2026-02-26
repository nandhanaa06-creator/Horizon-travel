# tours/forms.py
from django import forms
from .models import SpecialTour, TourCategory # <-- Make sure TourCategory is imported!

# --- 1. THE NEW CATEGORY FORM ---
class TourCategoryForm(forms.ModelForm):
    class Meta:
        model = TourCategory
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'w-full p-3 border rounded-lg', 'placeholder': 'e.g., Winter Escapes'})
        }

# --- 2. YOUR EXISTING SPECIAL TOUR FORM ---
class SpecialTourForm(forms.ModelForm):
    class Meta:
        model = SpecialTour
        # Make sure 'category' is in this list!
        fields = ['category', 'title', 'cover_image', 'location', 'duration', 'price', 'short_description', 
                  'overview', 'flight_details', 'includes', 'itinerary', 'documents', 'pricing_packages']
        
        # Added a generic style dictionary to make everything look good in the dashboard
        widgets = {
            field: forms.TextInput(attrs={'class': 'w-full p-3 border border-gray-200 rounded-lg outline-none focus:ring-2 focus:ring-[#008080]'}) 
            for field in ['title', 'location', 'duration']
        }
        widgets['price'] = forms.NumberInput(attrs={'class': 'w-full p-3 border border-gray-200 rounded-lg outline-none focus:ring-2 focus:ring-[#008080]'})
        widgets['cover_image'] = forms.FileInput(attrs={'class': 'w-full p-3 border border-gray-200 rounded-lg bg-white'})
        
        # Make all our new text areas big enough to type in!
        text_areas = ['short_description', 'overview', 'flight_details', 'includes', 'itinerary', 'documents', 'pricing_packages']
        for area in text_areas:
            widgets[area] = forms.Textarea(attrs={'class': 'w-full p-3 border border-gray-200 rounded-lg outline-none focus:ring-2 focus:ring-[#008080]', 'rows': 4})