from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Hostel, Booking, RoommatePost
from .forms import HostelForm, BookingForm, RoommatePostForm

def is_landlord(user):
    profile = getattr(user, 'userprofile', None)
    return profile is not None and profile.role == 'landlord'

@login_required
def hostel_list(request):
    query = request.GET.get('q', '')
    hostels = Hostel.objects.all().order_by('-created_at')
    if query:
        hostels = hostels.filter(location__icontains=query) | hostels.filter(name__icontains=query)
    return render(request, 'hostels/hostel_list.html', {'hostels': hostels, 'query': query})

@login_required
def hostel_detail(request, pk):
    hostel = get_object_or_404(Hostel, pk=pk)
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.student = request.user
            booking.hostel = hostel
            booking.save()
            messages.success(request, "Booking request submitted!")
            return redirect('my_bookings')
    else:
        form = BookingForm()
    return render(request, 'hostels/hostel_detail.html', {'hostel': hostel, 'form': form})

@login_required
def add_hostel(request):
    if not is_landlord(request.user):
        messages.error(request, "Only landlords can post hostels.")
        return redirect('hostel_list')
    if request.method == 'POST':
        form = HostelForm(request.POST)
        if form.is_valid():
            hostel = form.save(commit=False)
            hostel.landlord = request.user
            hostel.save()
            messages.success(request, "Hostel listed successfully!")
            return redirect('hostel_list')
    else:
        form = HostelForm()
    return render(request, 'hostels/add_hostel.html', {'form': form})

@login_required
def my_bookings(request):
    if is_landlord(request.user):
        bookings = Booking.objects.filter(hostel__landlord=request.user).order_by('-created_at')
    else:
        bookings = Booking.objects.filter(student=request.user).order_by('-created_at')
    return render(request, 'hostels/my_bookings.html', {'bookings': bookings})

@login_required
def update_booking_status(request, pk, status):
    booking = get_object_or_404(Booking, pk=pk, hostel__landlord=request.user)
    if status in ['approved', 'rejected']:
        booking.status = status
        if status == 'approved' and booking.hostel.available_rooms > 0:
            booking.hostel.available_rooms -= 1
            booking.hostel.save()
        booking.save()
    return redirect('my_bookings')

@login_required
def roommate_list(request):
    posts = RoommatePost.objects.all().order_by('-created_at')
    if request.method == 'POST':
        form = RoommatePostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.student = request.user
            post.save()
            messages.success(request, "Roommate request posted!")
            return redirect('roommate_list')
    else:
        form = RoommatePostForm()
    return render(request, 'hostels/roommate_list.html', {'posts': posts, 'form': form})