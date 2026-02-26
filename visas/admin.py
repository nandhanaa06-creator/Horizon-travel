from django.contrib import admin
from .models import Country, VisaType,VisaEnquiry

admin.site.register(Country)
admin.site.register(VisaEnquiry)
@admin.register(VisaType)
class VisaTypeAdmin(admin.ModelAdmin):
    list_display = ('title', 'country', 'processing_time', 'price')
    list_filter = ('country',)
    search_fields = ('title', 'country__name')