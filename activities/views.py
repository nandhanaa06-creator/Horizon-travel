
# activities/views.py
from django.shortcuts import render,get_object_or_404
from .models import Attraction, AttractionTicket

def activity_list(request):
    attractions = Attraction.objects.all().order_by('-id')
    # Notice it points to your existing activities folder!
    return render(request, 'activities/activity_list.html', {'attractions': attractions})
def attraction_detail(request, slug):
    # This finds the specific folder (e.g., Burj Khalifa) using its slug
    attraction = get_object_or_404(Attraction, slug=slug)
    # This gets all tickets belonging to this attraction
    tickets = attraction.tickets.all()
    
    return render(request, 'activities/attraction_detail.html', {
        'attraction': attraction,
        'tickets': tickets
    })