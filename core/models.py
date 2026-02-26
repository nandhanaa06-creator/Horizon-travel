from django.db import models

class HeroSlide(models.Model):
    title = models.CharField(max_length=200, help_text="e.g., DISCOVER CALIFORNIA.")
    subtitle = models.CharField(max_length=300, help_text="e.g., Book your dream trip with exclusive deals today.")
    image = models.ImageField(upload_to='hero_sliders/', help_text="The big background image")
    
    # Primary Button (Yellow)
    button_text = models.CharField(max_length=50, default="Find Your Holidays")
    button_link = models.CharField(max_length=200, default="/tours/")
    
    # Secondary Button (Transparent with white border)
    button2_text = models.CharField(max_length=50, blank=True, null=True, help_text="Leave blank if you only want one button")
    button2_link = models.CharField(max_length=200, blank=True, null=True)
    
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0, help_text="1 shows first, 2 shows second, etc.")

    class Meta:
        ordering = ['order']
        verbose_name_plural = "Hero Sliders"

    def __str__(self):
        return self.title

class Testimonial(models.Model):
    customer_name = models.CharField(max_length=100)
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)], default=5, help_text="1 to 5 stars")
    review_text = models.TextField()
    is_published = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.customer_name} - {self.rating} Stars"
    
class VisaCountry(models.Model):
    name = models.CharField(max_length=100, help_text="e.g., CANADA VISA")
    image = models.ImageField(upload_to='visas/', help_text="Upload the circular globe image")
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name_plural = "Visa Countries"

    def __str__(self):
        return self.name