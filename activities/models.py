from django.db import models

class Activity(models.Model):
    CATEGORY_CHOICES = [
        ('Theme Park', 'Theme Park'),
        ('Observation Deck', 'Observation Deck'),
        ('Water Park', 'Water Park'),
        ('Safari & Outdoors', 'Safari & Outdoors'),
        ('Museum & Culture', 'Museum & Culture'),
    ]

    title = models.CharField(max_length=200, help_text="e.g., Burj Khalifa At The Top")
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    
    # Pricing
    original_price = models.DecimalField(max_digits=10, decimal_places=2, help_text="AED")
    discounted_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    
    # Details
    image = models.ImageField(upload_to='activities/')
    short_description = models.CharField(max_length=250)
    duration = models.CharField(max_length=100, help_text="e.g., 2-3 hours")
    
    is_featured = models.BooleanField(default=False, help_text="Show in the 'Hotselling' section on the homepage?")

    class Meta:
        verbose_name_plural = "Activities"

    def __str__(self):
        return self.title
    
# activities/models.py
from django.db import models
from django.utils.text import slugify

# 1. THE PARENT MODEL (The Main Folder / Card)
class Attraction(models.Model):
    title = models.CharField(max_length=200, help_text="e.g., Burj Khalifa, Desert Safari")
    slug = models.SlugField(unique=True, blank=True)
    cover_image = models.ImageField(upload_to='attractions/')
    description = models.TextField(blank=True, help_text="Short description for the main page.")

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

# 2. THE CHILD MODEL (The specific tickets inside the folder)
class AttractionTicket(models.Model):
    attraction = models.ForeignKey(Attraction, on_delete=models.CASCADE, related_name='tickets')
    title = models.CharField(max_length=200, help_text="e.g., Level 124 Standard Ticket, VIP Sunrise")
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration = models.CharField(max_length=100, blank=True, help_text="e.g., 2 Hours, Half Day")
    features = models.TextField(blank=True, help_text="What is included? Enter one per line.")
    ticket_image = models.ImageField(upload_to='ticket_images/', null=True, blank=True, help_text="Optional. Overrides the main folder image.")

    def __str__(self):
        return f"{self.attraction.title} - {self.title}"

    @property
    def features_list(self):
        return [x.strip() for x in self.features.split('\n') if x.strip()]