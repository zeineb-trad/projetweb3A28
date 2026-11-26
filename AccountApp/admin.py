from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Doctor, Patient, Specialty
from AppointmentApp.models import Appointment

# --- Inline : rendez-vous fi wost Doctor ---
class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 1

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    pass

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('username', 'first_name', 'last_name', 'license_number', 'phone')
    list_filter = ('specialties',)
    search_fields = ('username', 'first_name', 'last_name', 'license_number')
    list_per_page = 2
    inlines = [AppointmentStacked]

    fieldsets = (
        ('Informations utilisateur', {
            'fields': ('username', 'password', 'first_name', 'last_name', 'email')
        }),
        ('Informations médecin', {
            'fields': ('license_number', 'phone', 'specialties')
        }),
        ('Planification', {
            'fields': ('created_at', 'updated_at')
        }),
    )

    readonly_fields = ('created_at', 'updated_at')

    def get_readonly_fields(self, request, obj=None):
        # license_number ne doit pas être modifié après la création
        if obj:
            return ('license_number', 'created_at', 'updated_at')
        return ('created_at', 'updated_at')

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('username', 'first_name', 'last_name', 'national_id', 'phone', 'birth_date')
    search_fields = ('username', 'first_name', 'last_name', 'national_id')
    list_per_page = 2

    fieldsets = (
        ('Informations utilisateur', {
            'fields': ('username', 'password', 'first_name', 'last_name', 'email')
        }),
        ('Informations patient', {
            'fields': ('national_id', 'phone', 'birth_date')
        }),
        ('Planification', {
            'fields': ('created_at', 'updated_at')
        }),
    )

    readonly_fields = ('created_at', 'updated_at')

    def get_readonly_fields(self, request, obj=None):
        # national_id ne doit pas être modifié après la création
        if obj:
            return ('national_id', 'created_at', 'updated_at')
        return ('created_at', 'updated_at')

@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    list_per_page = 2