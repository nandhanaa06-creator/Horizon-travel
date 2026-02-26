from django import forms
from tours.models import TourPackage, AboutUs
from activities.models import Attraction, AttractionTicket  # <-- Changed from tours.models
from visas.models import Country

class TourPackageForm(forms.ModelForm):
    class Meta:
        model = TourPackage
        fields = ['title', 'category', 'destination', 'nights', 'days', 'original_price', 'discounted_price', 'cover_image', 'is_featured', 'is_sold_out']
        
        widgets = {
            'title': forms.TextInput(attrs={'class': 'w-full border border-gray-300 p-2 rounded focus:outline-none focus:border-[#008080]'}),
            'category': forms.Select(attrs={'class': 'w-full border border-gray-300 p-2 rounded focus:outline-none focus:border-[#008080]'}),
            'destination': forms.Select(attrs={'class': 'w-full border border-gray-300 p-2 rounded focus:outline-none focus:border-[#008080]'}),
            'nights': forms.NumberInput(attrs={'class': 'w-full border border-gray-300 p-2 rounded focus:outline-none focus:border-[#008080]'}),
            'days': forms.NumberInput(attrs={'class': 'w-full border border-gray-300 p-2 rounded focus:outline-none focus:border-[#008080]'}),
            'original_price': forms.NumberInput(attrs={'class': 'w-full border border-gray-300 p-2 rounded focus:outline-none focus:border-[#008080]'}),
            'discounted_price': forms.NumberInput(attrs={'class': 'w-full border border-gray-300 p-2 rounded focus:outline-none focus:border-[#008080]'}),
            'cover_image': forms.FileInput(attrs={'class': 'w-full border border-gray-300 p-2 rounded focus:outline-none focus:border-[#008080] bg-white'}),
        }

class VisaForm(forms.ModelForm):
    class Meta:
        model = Country
        fields = ['name', 'flag_image']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'w-full border border-gray-300 p-2 rounded focus:outline-none focus:border-[#008080]'}),
            'flag_image': forms.FileInput(attrs={'class': 'w-full border border-gray-300 p-2 rounded focus:outline-none focus:border-[#008080] bg-white'}),
        }

class CruiseForm(forms.ModelForm):
    class Meta:
        model = TourPackage
        fields = ['title', 'destination', 'nights', 'days', 'original_price', 'discounted_price', 'cover_image', 'is_featured', 'is_sold_out']
        
        widgets = {
            'title': forms.TextInput(attrs={'class': 'w-full border border-gray-300 p-2 rounded focus:outline-none focus:border-[#008080]'}),
            'destination': forms.Select(attrs={'class': 'w-full border border-gray-300 p-2 rounded focus:outline-none focus:border-[#008080]'}),
            'nights': forms.NumberInput(attrs={'class': 'w-full border border-gray-300 p-2 rounded focus:outline-none focus:border-[#008080]'}),
            'days': forms.NumberInput(attrs={'class': 'w-full border border-gray-300 p-2 rounded focus:outline-none focus:border-[#008080]'}),
            'original_price': forms.NumberInput(attrs={'class': 'w-full border border-gray-300 p-2 rounded focus:outline-none focus:border-[#008080]'}),
            'discounted_price': forms.NumberInput(attrs={'class': 'w-full border border-gray-300 p-2 rounded focus:outline-none focus:border-[#008080]'}),
            'cover_image': forms.FileInput(attrs={'class': 'w-full border border-gray-300 p-2 rounded focus:outline-none focus:border-[#008080] bg-white'}),
        }

class AboutUsForm(forms.ModelForm):
    class Meta:
        model = AboutUs
        fields = '__all__'
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'w-full border border-gray-300 p-3 rounded-sm focus:outline-none focus:border-[#008080]'
            
            if isinstance(field.widget, forms.Textarea):
                field.widget.attrs['rows'] = 3

class AttractionForm(forms.ModelForm):
    class Meta:
        model = Attraction
        fields = ['title', 'cover_image', 'description']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'w-full border border-gray-300 p-3 rounded focus:outline-none focus:border-[#008080]'}),
            'cover_image': forms.FileInput(attrs={'class': 'w-full border border-gray-300 p-3 rounded bg-white'}),
            'description': forms.Textarea(attrs={'class': 'w-full border border-gray-300 p-3 rounded focus:outline-none focus:border-[#008080]', 'rows': 3}),
        }

class AttractionTicketForm(forms.ModelForm):
    class Meta:
        model = AttractionTicket
        fields = ['attraction', 'title', 'price', 'duration', 'features']
        widgets = {
            'attraction': forms.Select(attrs={'class': 'w-full border border-gray-300 p-3 rounded focus:outline-none focus:border-[#008080]'}),
            'title': forms.TextInput(attrs={'class': 'w-full border border-gray-300 p-3 rounded focus:outline-none focus:border-[#008080]'}),
            'price': forms.NumberInput(attrs={'class': 'w-full border border-gray-300 p-3 rounded focus:outline-none focus:border-[#008080]'}),
            'duration': forms.TextInput(attrs={'class': 'w-full border border-gray-300 p-3 rounded focus:outline-none focus:border-[#008080]'}),
            'features': forms.Textarea(attrs={'class': 'w-full border border-gray-300 p-3 rounded focus:outline-none focus:border-[#008080]', 'rows': 4}),
        }

# dashboard/forms.py
# dashboard/forms.py
from activities.models import AttractionTicket
from django import forms

class AttractionTicketForm(forms.ModelForm):
    class Meta:
        model = AttractionTicket
        fields = ['attraction', 'title', 'price','ticket_image', 'duration', 'features']
        widgets = {
            'attraction': forms.Select(attrs={'class': 'w-full p-3 border border-gray-200 rounded-lg focus:ring-2 focus:ring-[#008080] outline-none'}),
            'title': forms.TextInput(attrs={'class': 'w-full p-3 border border-gray-200 rounded-lg focus:ring-2 focus:ring-[#008080] outline-none', 'placeholder': 'e.g., Standard Entry Ticket'}),
            'price': forms.NumberInput(attrs={'class': 'w-full p-3 border border-gray-200 rounded-lg focus:ring-2 focus:ring-[#008080] outline-none', 'placeholder': 'e.g., 145'}),
            'duration': forms.TextInput(attrs={'class': 'w-full p-3 border border-gray-200 rounded-lg focus:ring-2 focus:ring-[#008080] outline-none', 'placeholder': 'e.g., 2 Hours'}),
            'features': forms.Textarea(attrs={'class': 'w-full p-3 border border-gray-200 rounded-lg focus:ring-2 focus:ring-[#008080] outline-none', 'rows': 4, 'placeholder': 'Enter features (one per line)'}),
        }

from tours.models import TourCategory

class TourCategoryForm(forms.ModelForm):
    class Meta:
        model = TourCategory
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'w-full p-3 border rounded-lg', 'placeholder': 'e.g., Winter Escapes'})
        }

# Also, update your SpecialTourForm to include the 'category' field!