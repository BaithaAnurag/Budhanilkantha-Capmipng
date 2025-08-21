from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.home, name='home'),
    path('booking/', views.booking_view, name='booking'),
    path('booking-success/', views.booking_success, name='booking_success'),
    path('about/', views.about_view, name='about'),
    path('gallry/',views.gallery_view,name='gallery_view'),
    path('contact/', views.contact, name='contact'),
    path('blog/', views.blog, name='blog'),
    path('pricing/', views.pricing, name='pricing'),
    path('blog/<int:pk>/', views.blog_detail, name='blog_detail'),


]  
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)