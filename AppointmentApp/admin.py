from django.contrib import admin
from .models import Appointment

@admin.action(description="Make them confirmed")
def confirmed_appointment(modeladmin, request, queryset):
    queryset.update(status="CONFIRMED")

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('doctor', 'patient', 'appointment_date', 'status', 'duration_minutes')
    list_filter = ('status', 'appointment_date')
    search_fields = ('doctor__username', 'patient__username', 'reason')
    list_per_page = 2

    # <-- HETHI ELLI KENET NE9SA : bech el action tadhhar fel admin
    actions = [confirmed_appointment]

    fieldsets = (
        ('Description', {
            'fields': ("reason", "status", "prescription")
        }),
        ('Date + Duration', {
            'fields': ("appointment_date", "duration_minutes")
        }),
        ('Patients/Doctors', {
            'fields': ("doctor", "patient")
        }),
        ('Planification', {
            'fields': ("created_at", "updated_at")
        }),
    )

    readonly_fields = ("created_at", "updated_at")