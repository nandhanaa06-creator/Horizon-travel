from django.shortcuts import render
from .models import Country

def visa_list(request):
    # This grabs all countries and automatically pulls their connected visa types
    countries = Country.objects.prefetch_related('visas').all()
    
    context = {
        'countries': countries
    }
    return render(request, 'visas/visa_list.html', context)

# visas/views.py
from django.shortcuts import render, get_object_or_404
from .models import Country

# visas/views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Country, VisaEnquiry

def visa_detail(request, pk):
    visa = get_object_or_404(Country, pk=pk)

    if request.method == 'POST':
        # 1. Grab the data from the HTML form using the 'name' attributes
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        nationality = request.POST.get('nationality')

        # 2. Save it to the Database
        VisaEnquiry.objects.create(
            visa_country=visa,
            full_name=full_name,
            email=email,
            phone=phone,
            nationality=nationality
        )

        # 3. Show a success message and refresh the page
        messages.success(request, 'Thank you! Your application has been received. Our team will contact you shortly.')
        return redirect('visa_detail', pk=visa.pk)

    context = {
        'visa': visa
    }
    return render(request, 'visas/visa_detail.html', context)

def uae_visas(request):
    return render(request, 'visas/uae_visas.html')

def golden_visa(request):
    return render(request, 'visas/golden_visa.html')