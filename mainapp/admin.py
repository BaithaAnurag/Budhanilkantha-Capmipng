from django.contrib import admin
from django.http import HttpResponse
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from .models import ContactMessage
from .models import Booking, Feature, Testimonial, About,GalleryImage,HeroVideo,HomeImage, Blog


## Features 
admin.site.register(Feature)


#Testimonial Register
admin.site.register(Testimonial)

#About 
admin.site.register(About)

admin.site.register(GalleryImage)

admin.site.register(HeroVideo)

admin.site.register(HomeImage)

#Bookig register 

@admin.action(description="Export selected bookings to Excel")
def export_bookings_excel(modeladmin, request, queryset):
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = 'Bookings'

    headers = ['Name', 'Email', 'Phone', 'Check-in', 'Check-out', 'Guests', 'Created At']
    sheet.append(headers)

    header_font = Font(bold=True, color='FFFFFF')
    header_fill = PatternFill(start_color='4F81BD', end_color='4F81BD', fill_type='solid')
    for col_num, _ in enumerate(headers, 1):
        cell = sheet.cell(row=1, column=col_num)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal='center')

    for booking in queryset:
        sheet.append([
            booking.name,
            booking.email,
            booking.phone,
            booking.check_in.strftime('%Y-%m-%d'),
            booking.check_out.strftime('%Y-%m-%d'),
            getattr(booking, 'guests', getattr(booking, 'No_guests', '')),
            booking.created_at.strftime('%Y-%m-%d %H:%M'),
        ])

    for column_cells in sheet.columns:
        max_length = 0
        column = column_cells[0].column_letter
        for cell in column_cells:
            if cell.value:
                max_length = max(max_length, len(str(cell.value)))
        sheet.column_dimensions[column].width = max_length + 2

    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=bookings.xlsx'
    workbook.save(response)
    return response

@admin.action(description="Export selected bookings to PDF")
def export_bookings_pdf(modeladmin, request, queryset):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename=bookings.pdf'

    p = canvas.Canvas(response, pagesize=letter)
    width, height = letter

    y = height - 50
    x = 50

    p.setFont("Helvetica-Bold", 16)
    p.drawString(x, y, "Booking List")
    y -= 40

    p.setFont("Helvetica-Bold", 12)
    headers = ['Name', 'Email', 'Phone', 'Check-in', 'Check-out', 'Guests', 'Created At']
    col_widths = [80, 140, 80, 70, 70, 50, 100]

    for i, header in enumerate(headers):
        p.drawString(x + sum(col_widths[:i]), y, header)
    y -= 20

    p.setFont("Helvetica", 10)
    for booking in queryset:
        if y < 50:
            p.showPage()
            y = height - 50
            p.setFont("Helvetica-Bold", 12)
            for i, header in enumerate(headers):
                p.drawString(x + sum(col_widths[:i]), y, header)
            y -= 20
            p.setFont("Helvetica", 10)

        values = [
            booking.name,
            booking.email,
            booking.phone,
            booking.check_in.strftime('%Y-%m-%d'),
            booking.check_out.strftime('%Y-%m-%d'),
            str(getattr(booking, 'guests', getattr(booking, 'No_guests', ''))),
            booking.created_at.strftime('%Y-%m-%d %H:%M'),
        ]
        for i, value in enumerate(values):
            p.drawString(x + sum(col_widths[:i]), y, value)
        y -= 15

    p.showPage()
    p.save()
    return response

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'check_in', 'check_out', 'No_guests', 'created_at')
    list_filter = ('check_in', 'check_out')
    search_fields = ('name', 'email', 'phone')
    ordering = ('-created_at',)
    readonly_fields = ('created_at',)
    actions = [export_bookings_excel, export_bookings_pdf]





@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'created_at')
    search_fields = ('name', 'email', 'message')
    list_filter = ('created_at',)
    ordering = ('-created_at',)


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('title', 'short_about', 'created_at')
    search_fields = ('title', 'about', 'content')
    list_filter = ('created_at',)
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)
    list_per_page = 10

    def short_about(self, obj):
        return (obj.about[:50] + '...') if len(obj.about) > 50 else obj.about
    short_about.short_description = 'About'