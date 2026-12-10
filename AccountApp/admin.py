from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Doctor, Patient, Specialty

class BaseUserAdmin(UserAdmin):
    """UserAdmin enregistre le mot de passe de façon hachée."""
    business_id = None  # identifiant métier non modifiable après création

    def get_readonly_fields(self, request, obj=None):
        fields = list(super().get_readonly_fields(request, obj))
        if obj is not None:
            fields.append(self.business_id)
        return fields


@admin.register(Doctor)
class DoctorAdmin(BaseUserAdmin):
    business_id = 'license_number'
    list_display = ('username', 'phone')
    list_filter = ('username',)
    search_fields = ('license_number', 'phone',)
    filter_horizontal = ('specialties', 'groups', 'user_permissions')
    ordering=('license_number',)
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Informations personnelles', {'fields': ('first_name', 'last_name', 'email')}),
        ('Médecin', {'fields': ('license_number', 'phone', 'specialties')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Dates importantes', {'fields': ('last_login', 'date_joined')}),
    )
    add_fieldsets = (
        (None, {'fields': ('username', 'password1', 'password2')}),
        ('Informations personnelles', {'fields': ('first_name', 'last_name', 'email')}),
        ('Médecin', {'fields': ('license_number', 'phone', 'specialties')}),
    )


@admin.register(Patient)
class PatientAdmin(BaseUserAdmin):
    business_id = 'national_id'
    list_display = ('username', 'first_name', 'last_name', 'national_id', 'phone', 'birth_date')
    list_filter = ()
    search_fields = ('username', 'first_name', 'last_name', 'national_id')
    filter_horizontal = ('groups', 'user_permissions')
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Informations personnelles', {'fields': ('first_name', 'last_name', 'email')}),
        ('Patient', {'fields': ('national_id', 'phone', 'birth_date')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Dates importantes', {'fields': ('last_login', 'date_joined')}),
    )
    add_fieldsets = (
        (None, {'fields': ('username', 'password1', 'password2')}),
        ('Informations personnelles', {'fields': ('first_name', 'last_name', 'email')}),
        ('Patient', {'fields': ('national_id', 'phone', 'birth_date')}),
    )
    def get_readonly_fields(self, request, obj=None):
        if obj:  # modification : le CIN n'est plus modifiable
            return ('national_id',)
        return ()

@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
