from django.db import models

class Country(models.Model):
    name = models.CharField(max_length=100)
    flag_image = models.ImageField(upload_to='flags/')
    
    class Meta:
        verbose_name_plural = "Countries" # This fixes a typo in the admin panel so it doesn't say "Countrys"

    def __str__(self):
        return self.name

class VisaType(models.Model):
    country = models.ForeignKey(Country, on_delete=models.CASCADE, related_name='visas')
    title = models.CharField(max_length=200, help_text="e.g., 30 Days Tourist Visa")
    processing_time = models.CharField(max_length=100, help_text="e.g., 3-5 Working Days")
    validity = models.CharField(max_length=100, help_text="e.g., 60 Days from issuance")
    price = models.DecimalField(max_digits=10, decimal_places=2, help_text="AED")
    required_documents = models.TextField(help_text="List the documents needed (e.g., Passport, Photo, Bank Statement)")

    def __str__(self):
        return f"{self.title} - {self.country.name}"
    
# visas/models.py

# visas/models.py
class VisaEnquiry(models.Model):
    # Your existing fields...
    visa_country = models.ForeignKey(Country, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    nationality = models.CharField(max_length=100)
    submitted_at = models.DateTimeField(auto_now_add=True)
    
    # ADD THIS NEW FIELD
    STATUS_CHOICES = (
        ('New', 'New'),
        ('Contacted', 'Contacted'),
        ('Closed', 'Closed'),
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='New')

    def __str__(self):
        return f"{self.full_name} - {self.visa_country.name}"