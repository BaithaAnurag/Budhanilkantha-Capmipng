from django.db import models

# Create your models here.
class Booking(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    check_in = models.DateField()
    check_out = models.DateField()
    No_guests = models.PositiveIntegerField()
    message = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Booking by {self.name} from {self.check_in} to {self.check_out}"
    
##Feature Models
class Feature(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.ImageField(upload_to='features/')

    def __str__(self):
        return self.title    
    
##Testimonial Models    
class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    message = models.TextField()
    photo = models.ImageField(upload_to='testimonials/')

    def __str__(self):
        return self.name    


class About(models.Model):
    title = models.CharField(max_length=100, default="About Us")
    description = models.TextField()
    image = models.ImageField(upload_to='about/')

    def __str__(self):
        return self.title

#Gallry
class GalleryImage(models.Model):
    image = models.ImageField(upload_to='gallery/')
    caption = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.caption or f"Image {self.id}"


class HeroVideo(models.Model):
    title = models.CharField(max_length=100)
    video = models.FileField(upload_to='videos/')  # store in /media/videos/

    def __str__(self): 
        return self.title
    

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.email})"


class HomeImage(models.Model):
    image = models.ImageField(upload_to='home_images/')
    overlay_text = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.overlay_text or "Image"
    

##Blogs Template 
class Blog(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='blog/')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    about = models.CharField(max_length=300, help_text="Short blog summary", blank=True)

    def __str__(self):
        return self.title
