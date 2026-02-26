from django.db import models
from django.utils.text import slugify

# --- DESTINATIONS ---

class Destination(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, help_text="Used for the URL (e.g., switzerland-tours)")
    image = models.ImageField(upload_to='destinations/', blank=True, null=True)

    def __str__(self):
        return self.name



# --- HOLIDAYS & TOURS ---

class TourPackage(models.Model):
    CATEGORY_CHOICES = (
        ('holiday', 'All Holidays'),
        ('staycation', 'Staycations'),
        ('eid', 'Eid Tours'),
        ('cruise', 'Cruise Packages'),
        ('cruise_land', 'Cruise + Land Packages'),
        ('aroya', 'AROYA Cruise Packages'),
    )
    
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='holiday')
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='tours')
    
    # Duration
    nights = models.PositiveIntegerField()
    days = models.PositiveIntegerField()
    
    # Pricing
    original_price = models.DecimalField(max_digits=10, decimal_places=2, help_text="AED")
    discounted_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    
    # Status & Display
    cover_image = models.ImageField(upload_to='tour_covers/')
    is_featured = models.BooleanField(default=False, help_text="Show on homepage?")
    is_sold_out = models.BooleanField(default=False)
    
    def __str__(self):
        return self.title

class ItineraryDay(models.Model):
    tour = models.ForeignKey(TourPackage, on_delete=models.CASCADE, related_name='itinerary')
    day_number = models.PositiveIntegerField()
    title = models.CharField(max_length=200, help_text="e.g., Arrival in Dubai")
    description = models.TextField()

    class Meta:
        ordering = ['day_number'] # Ensures days always display in order (1, 2, 3...)

    def __str__(self):
        return f"Day {self.day_number}: {self.tour.title}"

# --- SITE CONTENT ---

class AboutUs(models.Model):
    # 1. THE STORY
    main_heading = models.CharField(max_length=255, default="Horizon, Crossing the winds")
    intro_paragraph_1 = models.TextField(blank=True)
    intro_paragraph_2 = models.TextField(blank=True)
    intro_paragraph_3 = models.TextField(blank=True)
    
    # 2. WHAT WE STAND FOR
    stand_for_intro = models.TextField(blank=True)
    vision_text = models.TextField(blank=True)
    mission_text = models.TextField(blank=True)
    
    # 3. THE LISTS
    operating_principles = models.TextField(blank=True, help_text="Enter one principle per line.")
    what_we_do = models.TextField(blank=True, help_text="Enter one service per line.")
    proof_of_impact = models.TextField(blank=True, help_text="Enter one stat per line.")
    
    # 4. LEADERSHIP
    founder_name = models.CharField(max_length=255, blank=True, default="Founder Name")
    founder_title = models.CharField(max_length=255, blank=True, default="Founder & Group Entrepreneur")
    founder_story_1 = models.TextField(blank=True)
    founder_story_2 = models.TextField(blank=True)
    
    # 5. PORTFOLIO & BELIEF
    portfolio_intro = models.TextField(blank=True)
    portfolio_points = models.TextField(blank=True, help_text="Enter one portfolio point per line.")
    founders_belief_quote = models.TextField(blank=True)
    founders_belief_highlight = models.TextField(blank=True, help_text="The bolded text at the very end.")

    class Meta:
        verbose_name_plural = "About Us Settings"

    def __str__(self):
        return "Company About Us Information"

    # --- HELPER FUNCTIONS FOR FRONTEND BULLET POINTS ---
    @property
    def principles_list(self):
        return [x.strip() for x in self.operating_principles.split('\n') if x.strip()]
        
    @property
    def what_we_do_list(self):
        return [x.strip() for x in self.what_we_do.split('\n') if x.strip()]
        
    @property
    def impact_list(self):
        return [x.strip() for x in self.proof_of_impact.split('\n') if x.strip()]
        
    @property
    def portfolio_list(self):
        return [x.strip() for x in self.portfolio_points.split('\n') if x.strip()]
    
# tours/models.py

class SpecialTour(models.Model):
    title = models.CharField(max_length=200, help_text="e.g., Umrah Package by Air")
    slug = models.SlugField(unique=True, blank=True)
    cover_image = models.ImageField(upload_to='special_tours/')
    location = models.CharField(max_length=100)
    duration = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Starting price")
    short_description = models.TextField(max_length=300, help_text="Short summary for the main cards.")
    
    # --- NEW DETAIL PAGE FIELDS ---
    overview = models.TextField(blank=True, help_text="The long description for the inside page.")
    flight_details = models.TextField(blank=True, help_text="Airlines, luggage info, and departure dates.")
    includes = models.TextField(blank=True, help_text="What is included? Type one item per line.")
    itinerary = models.TextField(blank=True, help_text="Day by day plan. Type one day per line (e.g., Day 1: Arrival at Hotel)")
    documents = models.TextField(blank=True, help_text="Required documents. Type one per line.")
    pricing_packages = models.TextField(blank=True, help_text="Pricing tiers. Type one per line (e.g., Economy Quad - AED 3100)")
    
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    # --- MAGIC HELPERS FOR THE FRONTEND ---
    # These automatically turn your multi-line text boxes into lists so we can style them!
    @property
    def includes_list(self):
        return [x.strip() for x in self.includes.split('\n') if x.strip()]
    
    @property
    def itinerary_list(self):
        return [x.strip() for x in self.itinerary.split('\n') if x.strip()]
        
    @property
    def documents_list(self):
        return [x.strip() for x in self.documents.split('\n') if x.strip()]
        
    @property
    def packages_list(self):
        return [x.strip() for x in self.pricing_packages.split('\n') if x.strip()]
    
# tours/models.py
from django.db import models
from django.utils.text import slugify

# --- 1. THE CATEGORY MODEL ---
class TourCategory(models.Model):
    name = models.CharField(max_length=100, unique=True, help_text="e.g., Umrah Packages")
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

# --- 2. THE SPECIAL TOUR MODEL ---
class SpecialTour(models.Model):
    # The Category Link
    category = models.ForeignKey(TourCategory, on_delete=models.SET_NULL, null=True, blank=True, related_name='tours')
    
    # The Main Fields
    title = models.CharField(max_length=200, help_text="e.g., Umrah Package by Air")
    slug = models.SlugField(unique=True, blank=True)
    cover_image = models.ImageField(upload_to='special_tours/')
    location = models.CharField(max_length=100)
    duration = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Starting price")
    short_description = models.TextField(max_length=300, help_text="Short summary for the main cards.")
    
    # The Detail Page Fields
    overview = models.TextField(blank=True, help_text="The long description for the inside page.")
    flight_details = models.TextField(blank=True, help_text="Airlines, luggage info, and departure dates.")
    includes = models.TextField(blank=True, help_text="What is included? Type one item per line.")
    itinerary = models.TextField(blank=True, help_text="Day by day plan. Type one day per line (e.g., Day 1: Arrival at Hotel)")
    documents = models.TextField(blank=True, help_text="Required documents. Type one per line.")
    pricing_packages = models.TextField(blank=True, help_text="Pricing tiers. Type one per line (e.g., Economy Quad - AED 3100)")
    
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    # Magic Helpers
    @property
    def includes_list(self):
        return [x.strip() for x in self.includes.split('\n') if x.strip()]
    
    @property
    def itinerary_list(self):
        return [x.strip() for x in self.itinerary.split('\n') if x.strip()]
        
    @property
    def documents_list(self):
        return [x.strip() for x in self.documents.split('\n') if x.strip()]
        
    @property
    def packages_list(self):
        return [x.strip() for x in self.pricing_packages.split('\n') if x.strip()]