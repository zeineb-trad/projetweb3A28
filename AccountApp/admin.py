from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.forms import UserCreationForm
from .models import Doctor, Patient, Specialty

@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

@admin.register(Doctor)
class DoctorAdmin(UserAdmin):
    # Formulaire de création : bech el password yet-hashé
    add_form = UserCreationForm

    list_display = ('username', 'last_name', 'first_name', 'license_number', 'phone')
    search_fields = ('username', 'last_name', 'first_name', 'license_number')

    # Page "Add Doctor" - BLECH usable_password
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'password1', 'password2', 'first_name', 'last_name', 'email', 'license_number', 'phone', 'specialties'),
        }),
    )

    # Page "Change Doctor" - BLECH usable_password
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'email')}),
        ('Doctor info', {'fields': ('license_number', 'phone', 'specialties')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )

    def get_readonly_fields(self, request, obj=None):
        if obj:
            return ('license_number',)
        return ()

@admin.register(Patient)
class PatientAdmin(UserAdmin):
    add_form = UserCreationForm

    list_display = ('username', 'last_name', 'first_name', 'national_id', 'phone')
    search_fields = ('username', 'last_name', 'first_name', 'national_id')

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'password1', 'password2', 'first_name', 'last_name', 'email', 'national_id', 'phone', 'birth_date'),
        }),
    )

    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'email')}),
        ('Patient info', {'fields': ('national_id', 'phone', 'birth_date')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )

    def get_readonly_fields(self, request, obj=None):
        if obj:
            return ('national_id',)
        return ()