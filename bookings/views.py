from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Booking
from travel.models import TravelOption

@login_required
def create_booking(request, option_id):
    travel_option = get_object_or_404(TravelOption, id=option_id)
    
    if request.method == 'POST':
        try:
            seats = int(request.POST.get('seats', 0))
        except ValueError:
            seats = 0
            
        if seats <= 0:
            messages.error(request, 'Please enter a valid number of seats (1 or more).')
        elif seats > travel_option.available_seats:
            messages.error(request, f'Sorry, only {travel_option.available_seats} seats are available.')
        else:
            # Valid booking calculations
            total_price = travel_option.price * seats
            
            # Reduce available seats on the option
            travel_option.available_seats -= seats
            travel_option.save()
            
            # Create booking record
            Booking.objects.create(
                user=request.user,
                travel_option=travel_option,
                seats=seats,
                total_price=total_price,
                status='Confirmed'
            )
            
            messages.success(request, f'Successfully booked {seats} seats for {travel_option.destination}!')
            return redirect('my_bookings')
            
    return render(request, 'bookings/booking_form.html', {'option': travel_option})

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-booking_date')
    return render(request, 'bookings/my_bookings.html', {'bookings': bookings})

@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    
    if request.method == 'POST' and booking.status == 'Confirmed':
        # Change booking status
        booking.status = 'Cancelled'
        booking.save()
        
        # Restore seats to the travel option
        travel_option = booking.travel_option
        travel_option.available_seats += booking.seats
        travel_option.save()
        
        messages.success(request, 'Your booking has been cancelled and the seats have been restored.')
        
    return redirect('my_bookings')
