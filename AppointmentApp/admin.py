from django.contrib import admin

from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('appointment_date', 'doctor', 'patient', 'status', 'duration_minutes')
    list_filter = ('status', 'doctor', 'appointment_date')
    search_fields = (
        'doctor__last_name', 'doctor__license_number',
        'patient__last_name', 'patient__national_id',
        'reason',
    )
    autocomplete_fields = ('doctor', 'patient')
    date_hierarchy = None
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Rendez-vous', {'fields': ('doctor', 'patient', 'appointment_date', 'duration_minutes', 'status')}),
        ('Détails', {'fields': ('reason', 'prescription')}),
        ('Suivi', {'fields': ('created_at', 'updated_at')}),
    )
