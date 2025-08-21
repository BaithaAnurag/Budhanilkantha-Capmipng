from django import forms
from .models import Booking, ContactMessage
from datetime import date
from django.core.exceptions import ValidationError

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['name', 'email', 'phone', 'check_in', 'check_out', 'No_guests', 'message']
        widgets = {
            'check_in': forms.DateInput(attrs={'type': 'date'}),
            'check_out': forms.DateInput(attrs={'type': 'date'}),
            'message': forms.Textarea(attrs={'rows': 3}),
        }

    def clean(self):
        cleaned_data = super().clean()
        check_in = cleaned_data.get('check_in')
        check_out = cleaned_data.get('check_out')
        today = date.today()

        # Prevent past check-in date
        if check_in and check_in < today:
            self.add_error('check_in', 'Check-in date cannot be in the past.')

        # Prevent past check-out date
        if check_out and check_out < today:
            self.add_error('check_out', 'Check-out date cannot be in the past.')

        # Prevent check-out before check-in
        if check_in and check_out and check_out < check_in:
            self.add_error('check_out', 'Check-out date cannot be before check-in.')

        if check_in and check_out:
          overlapping_bookings = Booking.objects.filter(
            check_in__lt=check_out,
            check_out__gt=check_in,
        )

        if overlapping_bookings.exists():
            raise ValidationError("Sorry, the selected dates are already booked.")    

        return cleaned_data



class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Your Name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Your Email'}),
            'message': forms.Textarea(attrs={'placeholder': 'Your Message'}),
        }