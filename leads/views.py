from django.shortcuts import render, redirect
from .forms import InquiryForm

def contact_page(request):
    if request.method == 'POST':
        # If the user clicked submit, grab their data
        form = InquiryForm(request.POST)
        if form.is_valid():
            form.save() # Saves it directly to your admin dashboard!
            return redirect('contact_success') # Send them to a thank you page
    else:
        # If they just arrived, show a blank form
        form = InquiryForm()

    return render(request, 'leads/contact.html', {'form': form})

def contact_success(request):
    return render(request, 'leads/success.html')