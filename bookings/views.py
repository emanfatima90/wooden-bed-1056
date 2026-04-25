from django.shortcuts import render, redirect, get_object_or_404
from .models import Booking
from .forms import BookingForm

# READ
def booking_list(request):
    bookings = Booking.objects.all()
    return render(request, 'list.html', {'bookings': bookings})

# CREATE
def booking_create(request):
    form = BookingForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('list')
    return render(request, 'form.html', {'form': form})

# UPDATE
def booking_update(request, id):
    booking = get_object_or_404(Booking, id=id)
    form = BookingForm(request.POST or None, instance=booking)
    if form.is_valid():
        form.save()
        return redirect('list')
    return render(request, 'form.html', {'form': form})

# DELETE
def booking_delete(request, id):
    booking = get_object_or_404(Booking, id=id)
    booking.delete()
    return redirect('list')
