from django import forms
from .models import Hostel, Booking, RoommatePost

class HostelForm(forms.ModelForm):
    class Meta:
        model = Hostel
        fields = ['name', 'location', 'monthly_rent', 'available_rooms', 'amenities', 'description']

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['move_in_date']
        widgets = {'move_in_date': forms.DateInput(attrs={'type': 'date'})}

class RoommatePostForm(forms.ModelForm):
    class Meta:
        model = RoommatePost
        fields = ['preferred_location', 'budget', 'habits', 'contact_info']