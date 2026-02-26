from django.contrib import admin
from .models import Activity

@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    # The columns you'll see in the main dashboard view
    list_display = ('title', 'category', 'duration', 'original_price', 'discounted_price', 'is_featured')
    
    # A sidebar to quickly filter tickets by category (e.g., Water Parks vs Theme Parks)
    list_filter = ('category', 'is_featured')
    
    # A search bar to find specific tickets
    search_fields = ('title',)
    
    # Edit prices or toggle the "featured" status without clicking into the item
    list_editable = ('original_price', 'discounted_price', 'is_featured')