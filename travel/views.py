from django.shortcuts import render
from .models import TravelOption

def travel_home(request):
    # Base queryset
    options = TravelOption.objects.all().order_by('datetime')
    
    # Get filter parameters
    travel_type = request.GET.get('type', '')
    source = request.GET.get('source', '')
    destination = request.GET.get('destination', '')
    date = request.GET.get('date', '')

    # Apply filters
    if travel_type:
        options = options.filter(type=travel_type)
    if source:
        options = options.filter(source__icontains=source)
    if destination:
        options = options.filter(destination__icontains=destination)
    if date:
        # Expected date format from HTML input type="date" is YYYY-MM-DD
        options = options.filter(datetime__date=date)

    context = {
        'options': options,
        'filters': {
            'type': travel_type,
            'source': source,
            'destination': destination,
            'date': date
        }
    }
    return render(request, 'travel/home.html', context)
