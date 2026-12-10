from django.contrib import admin
from django.utils import timezone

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
    actions = ('confirmer', 'annuler')

    @admin.action(description="Confirmer les rendez-vous sélectionnés")
    def confirmer(self, request, queryset):
        # update() ne déclenche pas auto_now : on renseigne updated_at ici
        n = queryset.update(status=Appointment.Status.CONFIRMED, updated_at=timezone.now())
        self.message_user(request, f"{n} rendez-vous confirmé(s).")

    @admin.action(description="Annuler les rendez-vous sélectionnés")
    def annuler(self, request, queryset):
        n = queryset.update(status=Appointment.Status.CANCELLED, updated_at=timezone.now())
        self.message_user(request, f"{n} rendez-vous annulé(s).")
