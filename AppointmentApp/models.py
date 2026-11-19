from django.db import models

# Create your models here.
class Appointment(models.Model):
    reason = models.TextField()
    prescription = models.FileField(upload_to='prescriptions/',blank=True,
    )

class Status (models.TextChoices):
        PENDING = 'PENDING', 'En attente'
        CONFIRMED = 'CONFIRMED', 'Confirmé'
        CANCELLED = 'CANCELLED', 'Annulé'

doctor = models.ForeignKey(
        'AccountApp.Doctor',
        on_delete=models.CASCADE,
        related_name='appointments',
    )
patient = models.ForeignKey('AccountApp.patient',
        on_delete=models.CASCADE,
        related_name='appointments',)

status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING,
        )

duration_minutes = models.PositiveIntegerField(default=30)
created_at = models.DateTimeField(auto_now_add=True)
updated_at = models.DateTimeField(auto_now=True)
appointment_date = models.DateTimeField()