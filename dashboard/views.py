from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages

# Consolidated Models
from tours.models import TourPackage, AboutUs
from activities.models import Attraction, AttractionTicket  # <-- Changed from tours.models
from visas.models import Country, VisaEnquiry 

# Consolidated Forms
from .forms import (
    TourPackageForm, VisaForm, CruiseForm, 
    AboutUsForm, AttractionForm, AttractionTicketForm
)

@staff_member_required(login_url='dashboard_login')
def dashboard_home(request):
    context = {
        'total_tours': TourPackage.objects.count(), 
        'new_leads': VisaEnquiry.objects.count(),
        'active_visas': Country.objects.count(),
    }
    return render(request, 'dashboard/dashboard.html', context)

# --- TOURS MANAGEMENT ---

@staff_member_required(login_url='dashboard_login')
def manage_tours(request):
    # Now strictly excludes staycations and cruises to keep this list pure
    tours = TourPackage.objects.filter(category__in=['holiday', 'eid']).order_by('-id')
    return render(request, 'dashboard/tours_list.html', {'tours': tours})

@staff_member_required(login_url='dashboard_login')
def add_tour(request):
    if request.method == 'POST':
        form = TourPackageForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('manage_tours')
    else:
        form = TourPackageForm()
    return render(request, 'dashboard/tour_form.html', {'form': form, 'title': 'Add New Tour'})

@staff_member_required(login_url='dashboard_login')
def edit_tour(request, pk):
    tour = get_object_or_404(TourPackage, pk=pk)
    if request.method == 'POST':
        form = TourPackageForm(request.POST, request.FILES, instance=tour)
        if form.is_valid():
            form.save()
            # Smart Redirect Logic: Sends you back to the specific manager you need
            if tour.category in ['cruise', 'cruise_land', 'aroya']:
                return redirect('manage_cruises')
            elif tour.category == 'staycation':
                return redirect('manage_staycations')
            return redirect('manage_tours')
    else:
        form = TourPackageForm(instance=tour)
    return render(request, 'dashboard/tour_form.html', {'form': form, 'tour': tour, 'title': 'Edit Tour'})

@staff_member_required(login_url='dashboard_login')
def delete_tour(request, pk):
    tour = get_object_or_404(TourPackage, pk=pk)
    category = tour.category # Store to redirect correctly after deletion
    if request.method == 'POST':
        tour.delete()
        if category in ['cruise', 'cruise_land', 'aroya']:
            return redirect('manage_cruises')
        elif category == 'staycation':
            return redirect('manage_staycations')
        return redirect('manage_tours')
    return render(request, 'dashboard/tour_confirm_delete.html', {'tour': tour})


# --- CRUISE MANAGEMENT ---

@staff_member_required(login_url='dashboard_login')
def manage_cruises(request):
    context = {
        'standard_cruises': TourPackage.objects.filter(category='cruise').order_by('-id'),
        'land_cruises': TourPackage.objects.filter(category='cruise_land').order_by('-id'),
        'aroya_cruises': TourPackage.objects.filter(category='aroya').order_by('-id'),
    }
    return render(request, 'dashboard/cruises_list.html', context)

@staff_member_required(login_url='dashboard_login')
def add_specific_cruise(request, cruise_type):
    category_map = {'standard': 'cruise', 'land': 'cruise_land', 'aroya': 'aroya'}
    title_map = {
        'standard': 'Add Cruise Destination', 
        'land': 'Add Cruise + Land Package', 
        'aroya': 'Add AROYA Cruise Package'
    }
    db_category = category_map.get(cruise_type, 'cruise')
    page_title = title_map.get(cruise_type, 'Add New Cruise')

    if request.method == 'POST':
        form = CruiseForm(request.POST, request.FILES)
        if form.is_valid():
            cruise = form.save(commit=False)
            cruise.category = db_category 
            cruise.save()
            return redirect('manage_cruises')
    else:
        form = CruiseForm()
    return render(request, 'dashboard/cruise_form.html', {'form': form, 'title': page_title})


# --- STAYCATIONS MANAGEMENT ---

@staff_member_required(login_url='dashboard_login')
def manage_staycations(request):
    staycations = TourPackage.objects.filter(category='staycation').order_by('-id')
    return render(request, 'dashboard/staycations_list.html', {'staycations': staycations})

@staff_member_required(login_url='dashboard_login')
def add_staycation(request):
    if request.method == 'POST':
        form = TourPackageForm(request.POST, request.FILES)
        if form.is_valid():
            staycation = form.save(commit=False)
            staycation.category = 'staycation'
            staycation.save()
            return redirect('manage_staycations')
    else:
        form = TourPackageForm(initial={'category': 'staycation'})
    return render(request, 'dashboard/tour_form.html', {'form': form, 'title': 'Add Staycation Deal'})


# --- VISAS & LEADS ---

@staff_member_required(login_url='dashboard_login')
def manage_visas(request):
    visas = Country.objects.all().order_by('-id')
    return render(request, 'dashboard/visas_list.html', {'visas': visas})

@staff_member_required(login_url='dashboard_login')
def add_visa(request):
    if request.method == 'POST':
        form = VisaForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('manage_visas')
    else:
        form = VisaForm()
    return render(request, 'dashboard/visa_form.html', {'form': form, 'title': 'Add New Visa'})

@staff_member_required(login_url='dashboard_login')
def edit_visa(request, pk):
    visa = get_object_or_404(Country, pk=pk)
    if request.method == 'POST':
        form = VisaForm(request.POST, request.FILES, instance=visa)
        if form.is_valid():
            form.save()
            return redirect('manage_visas')
    else:
        form = VisaForm(instance=visa)
    return render(request, 'dashboard/visa_form.html', {'form': form, 'visa': visa, 'title': 'Edit Visa'})

@staff_member_required(login_url='dashboard_login')
def delete_visa(request, pk):
    visa = get_object_or_404(Country, pk=pk)
    if request.method == 'POST':
        visa.delete()
        return redirect('manage_visas')
    return render(request, 'dashboard/visa_confirm_delete.html', {'visa': visa})

@staff_member_required(login_url='dashboard_login')
def customer_leads(request):
    leads = VisaEnquiry.objects.all().order_by('-submitted_at')
    return render(request, 'dashboard/leads_list.html', {'leads': leads})

@staff_member_required(login_url='dashboard_login')
def toggle_lead_status(request, pk):
    lead = get_object_or_404(VisaEnquiry, pk=pk)
    status_cycle = {'New': 'Contacted', 'Contacted': 'Closed', 'Closed': 'New'}
    lead.status = status_cycle.get(lead.status, 'New')
    lead.save()
    return redirect('customer_leads')

@staff_member_required(login_url='dashboard_login')
def delete_lead(request, pk):
    lead = get_object_or_404(VisaEnquiry, pk=pk)
    lead.delete()
    return redirect('customer_leads')


# --- ABOUT US PAGE ---

@staff_member_required(login_url='dashboard_login')
def manage_about_us(request):
    about_info, created = AboutUs.objects.get_or_create(id=1)
    
    if request.method == 'POST':
        form = AboutUsForm(request.POST, request.FILES, instance=about_info)
        if form.is_valid():
            form.save()
            messages.success(request, 'About Us page updated successfully!')
            return redirect('manage_about')
    else:
        form = AboutUsForm(instance=about_info)
        
    return render(request, 'dashboard/about_form.html', {'form': form, 'title': 'Edit About Us Page'})


# --- NEW SEPARATE ATTRACTIONS MANAGER ---

@staff_member_required(login_url='dashboard_login')
def manage_attractions(request):
    # This lists the PARENT folders (e.g., Burj Khalifa, Desert Safari)
    attractions = Attraction.objects.all().order_by('-id')
    return render(request, 'dashboard/attractions_list.html', {'attractions': attractions})

# dashboard/views.py
from activities.models import Attraction, AttractionTicket # Ensure correct app import
from .forms import AttractionForm, AttractionTicketForm #

# --- ATTRACTION FOLDERS (PARENT) ---

@staff_member_required(login_url='dashboard_login')
def manage_attractions(request):
    """List all main attraction categories (e.g., Burj Khalifa, Desert Safari)."""
    attractions = Attraction.objects.all().order_by('-id') #
    return render(request, 'dashboard/attractions_list.html', {'attractions': attractions}) #

@staff_member_required(login_url='dashboard_login')
def add_attraction(request):
    """Create a new main attraction folder."""
    if request.method == 'POST':
        form = AttractionForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('manage_attractions') #
    else:
        form = AttractionForm()
    return render(request, 'dashboard/attraction_form.html', {'form': form, 'title': 'Add New Attraction Folder'}) #

@staff_member_required(login_url='dashboard_login')
def edit_attraction(request, pk):
    """Edit an existing attraction folder."""
    attraction = get_object_or_404(Attraction, pk=pk) #
    if request.method == 'POST':
        form = AttractionForm(request.POST, request.FILES, instance=attraction)
        if form.is_valid():
            form.save()
            return redirect('manage_attractions') #
    else:
        form = AttractionForm(instance=attraction)
    return render(request, 'dashboard/attraction_form.html', {'form': form, 'title': 'Edit Attraction Folder'}) #

@staff_member_required(login_url='dashboard_login')
def delete_attraction(request, pk):
    """Delete an attraction folder and all its associated tickets."""
    attraction = get_object_or_404(Attraction, pk=pk) #
    if request.method == 'POST':
        attraction.delete()
        return redirect('manage_attractions') #
    return render(request, 'dashboard/tour_confirm_delete.html', {'tour': attraction}) #


# --- ATTRACTION TICKETS (CHILD) ---

@staff_member_required(login_url='dashboard_login')
def add_attraction_ticket(request):
    """Add a specific package (e.g., VIP Ticket) inside a folder."""
    if request.method == 'POST':
        form = AttractionTicketForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('manage_attractions') #
    else:
        form = AttractionTicketForm()
    # We can reuse the attraction_form.html as it is a standard form layout
    return render(request, 'dashboard/attraction_form.html', {'form': form, 'title': 'Add Specific Ticket Package'}) #

# dashboard/views.py
from .forms import AttractionTicketForm

# dashboard/views.py

@staff_member_required(login_url='dashboard_login')
def add_attraction_ticket(request):
    if request.method == 'POST':
        # WE NEED TO ADD request.FILES HERE TOO:
        form = AttractionTicketForm(request.POST, request.FILES) # <-- THIS IS THE MISSING PIECE
        if form.is_valid():
            form.save()
            return redirect('manage_attractions')
    else:
        form = AttractionTicketForm()
    
    return render(request, 'dashboard/attraction_form.html', {
        'form': form, 
        'title': 'Add New Ticket Package'
    })

@staff_member_required(login_url='dashboard_login')
def edit_attraction_ticket(request, pk):
    ticket = get_object_or_404(AttractionTicket, pk=pk)
    if request.method == 'POST':
        # Added request.FILES right after request.POST
        form = AttractionTicketForm(request.POST, request.FILES, instance=ticket)
        if form.is_valid():
            form.save()
            return redirect('manage_attractions')
    else:
        form = AttractionTicketForm(instance=ticket)
    return render(request, 'dashboard/attraction_form.html', {'form': form, 'title': 'Edit Ticket Package'})

@staff_member_required(login_url='dashboard_login')
def delete_attraction_ticket(request, pk):
    ticket = get_object_or_404(AttractionTicket, pk=pk)
    if request.method == 'POST':
        ticket.delete()
        return redirect('manage_attractions')
    # Reusing your existing delete confirmation template
    return render(request, 'dashboard/tour_confirm_delete.html', {'tour': ticket})

from tours.forms import TourCategoryForm



# 1. This view shows the list of all categories
@staff_member_required(login_url='dashboard_login')
def manage_categories(request):
    # We don't need to fetch categories here because the 
    # Context Processor handles it for the template!
    return render(request, 'dashboard/manage_categories.html')

# 2. This view handles the form to add a new category
@staff_member_required(login_url='dashboard_login')
def add_tour_category(request):
    from tours.forms import TourCategoryForm # Local import to avoid circular issues
    
    if request.method == 'POST':
        form = TourCategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('manage_categories')
    else:
        form = TourCategoryForm()
    
    return render(request, 'dashboard/attraction_form.html', {
        'form': form, 
        'title': 'Add New Tour Category'
    })

# dashboard/views.py
from tours.models import SpecialTour

@staff_member_required(login_url='dashboard_login')
def manage_special_tours(request):
    # Fetch all special tours to display in the dashboard table
    tours = SpecialTour.objects.all().order_by('-created_at')
    return render(request, 'dashboard/manage_special_tours.html', {'tours': tours})

# dashboard/views.py
from tours.forms import SpecialTourForm # Make sure this is imported at the top

@staff_member_required(login_url='dashboard_login')
def add_special_tour(request):
    if request.method == 'POST':
        # request.FILES is required for the cover_image to work!
        form = SpecialTourForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            # Redirect back to the management list we just created
            return redirect('manage_special_tours')
    else:
        form = SpecialTourForm()
    
    return render(request, 'dashboard/attraction_form.html', {
        'form': form,
        'title': 'Add New Special Tour'
    })