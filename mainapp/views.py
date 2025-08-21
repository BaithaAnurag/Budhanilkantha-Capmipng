from django.shortcuts import render, redirect, get_object_or_404
from django.core.mail import send_mail
from .forms import BookingForm, ContactForm
from .models import Feature,Testimonial, About, GalleryImage,HeroVideo,HomeImage,Blog
import requests
from django.conf import settings
from django.contrib import messages


# Create your views here.


def home(request):
    features = Feature.objects.all()
    testimonials = Testimonial.objects.all()  # fetch testimonials
    form = BookingForm()
    video =HeroVideo.objects.all()
    images =HomeImage.objects.all()
    posts=Blog.objects.all()

    return render(request, 'home.html', {
        'features': features,
        'testimonials': testimonials,
        'form': form,
        'video':video,
        'images':images,
        'posts':posts,
    })

# Room booking 
def booking_view(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('booking_success')
    else:
        form = BookingForm()
    return render(request, 'booking.html', {'form': form})

def booking_success(request):
    return render(request, 'booking_success.html')


##Email Verifications 
def booking_view(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save()
            # ✅ Send confirmation email
            send_mail(
                subject="Booking Confirmation - Budhanilkantha Camping",
                message=f"Dear {booking.name},\n\nThank you for booking from {booking.check_in} to {booking.check_out}.\nWe'll contact you shortly.\n\nBudhanilkantha Camping Team",
                from_email=None,  # uses DEFAULT_FROM_EMAIL
                recipient_list=[booking.email],
                fail_silently=False,
            )
            return redirect('booking_success')
    else:
        form = BookingForm()
    return render(request, 'booking.html', {'form': form})


def about_view(request):
    return render(request, 'about.html')

def gallery_view(request):
    gallery = GalleryImage.objects.all()
    return render(request, 'gallery.html', {'gallery': gallery})





def contact(request):
    form = ContactForm()
    success = False

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Optional: Validate reCAPTCHA
            recaptcha_response = request.POST.get('g-recaptcha-response')
            if recaptcha_response:
                r = requests.post(
                    'https://www.google.com/recaptcha/api/siteverify',
                    data={
                        'secret': settings.RECAPTCHA_SECRET_KEY,
                        'response': recaptcha_response
                    }
                )
                result = r.json()
                if not result.get('success'):
                    messages.error(request, 'Invalid reCAPTCHA. Try again.')
                    return render(request, 'contact.html', {'form': form})

            # Save message
            form.save()

            # Email
            send_mail(
                subject="New Contact Form Submission",
                message=f"{form.cleaned_data['name']} ({form.cleaned_data['email']}):\n\n{form.cleaned_data['message']}",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.CONTACT_EMAIL],
            )
            success = True
            form = ContactForm()

    return render(request, 'contact.html', {'form': form, 'success': success})


##Blogs View
def blog(request):
    posts = Blog.objects.order_by('-created_at')
    return render(request, 'blog.html', {'posts': posts})


#Blogs Detailed
def blog_detail(request, pk):
    post = get_object_or_404(Blog, pk=pk)
    return render(request, 'blog_detail.html', {'post': post})

##Price views
def pricing(request):
    return render(request, 'pricing.html')
