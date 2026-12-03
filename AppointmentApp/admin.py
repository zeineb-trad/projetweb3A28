from django.contrib import admin
from django.utils import timezone
from .models import Appointment

# --------------------------------------------------
# Filtre personnalisé : Date du rendez-vous
# --------------------------------------------------
class DateAppointmentFilter(admin.SimpleListFilter):
    title = 'Date du rendez-vous'
    parameter_name = 'appointment_date'

    def lookups(self, request, model_admin):
        return (
            ('past', 'Passés'),
            ('today', "Aujourd'hui"),
            ('future', 'À venir'),
        )

    def queryset(self, request, queryset):
        now = timezone.now()

        if self.value() == 'past':
            return queryset.filter(appointment_date__lt=now)

        if self.value() == 'today':
            return queryset.filter(appointment_date__date=now.date())

        if self.value() == 'future':
            return queryset.filter(appointment_date__gt=now)

        return queryset

# --------------------------------------------------
# Action personnalisée
# --------------------------------------------------
@admin.action(description="Make them confirmed")
def confirmed_appointment(modeladmin, request, queryset):
    queryset.update(status="CONFIRMED")

# --------------------------------------------------
# Administration du modèle Appointment
# --------------------------------------------------
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        'doctor',
        'patient',
        'appointment_date',
        'status',
        'duration_minutes',
    )
    list_filter = ('status', DateAppointmentFilter)
    search_fields = ('doctor__username', 'patient__username', 'reason')
    list_per_page = 20
    actions = [confirmed_appointment]

    fieldsets = (
        ('Description', {
            'fields': ('reason', 'status', 'prescription')
        }),
        ('Date + Duration', {
            'fields': ('appointment_date', 'duration_minutes')
        }),
        ('Patients / Doctors', {
            'fields': ('doctor', 'patient')
        }),
        ('Planification', {
            'fields': ('created_at', 'updated_at')
        }),
    )

    readonly_fields = ('created_at', 'updated_at')