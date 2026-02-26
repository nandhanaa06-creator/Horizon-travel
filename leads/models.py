from django.db import models

class Inquiry(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    subject = models.CharField(max_length=200, help_text="e.g., Japan Visa or Dubai Tour")
    message = models.TextField()
    
    # Automatically saves the exact date and time the form was submitted
    created_at = models.DateTimeField(auto_now_add=True) 
    
    # A handy checkbox for you to mark when you've replied to the customer
    is_resolved = models.BooleanField(default=False)

    class Meta:
        verbose_name_plural = "Inquiries"

    def __str__(self):
        return f"{self.name} - {self.subject}"