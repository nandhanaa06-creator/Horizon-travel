from django import forms
from .models import Inquiry

class InquiryForm(forms.ModelForm):
    class Meta:
        model = Inquiry
        # We don't include 'created_at' or 'is_resolved' because the user shouldn't set those!
        fields = ['name', 'email', 'phone', 'subject', 'message']
        
        # This adds Tailwind CSS classes directly to the generated HTML inputs
        widgets = {
            'name': forms.TextInput(attrs={'class': 'w-full border rounded p-2 mb-4', 'placeholder': 'Your Name'}),
            'email': forms.EmailInput(attrs={'class': 'w-full border rounded p-2 mb-4', 'placeholder': 'Your Email'}),
            'phone': forms.TextInput(attrs={'class': 'w-full border rounded p-2 mb-4', 'placeholder': 'Phone Number'}),
            'subject': forms.TextInput(attrs={'class': 'w-full border rounded p-2 mb-4', 'placeholder': 'Subject (e.g., Dubai Tour)'}),
            'message': forms.Textarea(attrs={'class': 'w-full border rounded p-2 mb-4', 'rows': 4, 'placeholder': 'How can we help you?'}),
        }