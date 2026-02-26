from django.contrib import admin
from .models import Inquiry

@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    # Shows these columns in your dashboard
    list_display = ('name', 'email', 'phone', 'subject', 'created_at', 'is_resolved')
    
    # Adds a filter sidebar so you can quickly find unread/unresolved messages
    list_filter = ('is_resolved', 'created_at')
    
    # Adds a search bar
    search_fields = ('name', 'email', 'subject')
    
    # Lets you click the checkbox directly from the list
    list_editable = ('is_resolved',)