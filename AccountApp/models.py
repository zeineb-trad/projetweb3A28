from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, MaxLengthValidator, RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError

# ---------- Validators : LAZEM ykounou FEL FOU9, 9bal les classes ----------
phone_validator = RegexValidator(
    r'^\d{8}$',
    message="Le numéro de téléphone doit être composé d'exactement 8 chiffres.",
)

def validate_birth_date(v):
    if v >= timezone.localdate():
        raise ValidationError("la date de naissance n'est pas valide")

# ---------- User ----------
class User(AbstractUser):
    pass

# ---------- Doctor ----------
class Doctor(User):
    license_number = models.CharField(
        max_length=6, unique=True,
        validators=[MinLengthValidator(6), MaxLengthValidator(6)]
    )
    phone = models.CharField(max_length=8, validators=[phone_validator])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    specialties = models.ManyToManyField(
        'Specialty',
        related_name='doctors',
        blank=True,
    )

    def __str__(self):
        return f"Dr {self.last_name} {self.first_name}"

    class Meta:
        verbose_name = "Doctor"
        verbose_name_plural = "Doctors"

# ---------- Patient ----------
class Patient(User):
    national_id = models.CharField(
        max_length=8, unique=True,
        validators=[
            RegexValidator(
                regex=r'^\d{8}$',
                message="Le CIN doit être composé d'exactement 8 chiffres.",
            ),
        ],
    )
    phone = models.CharField(max_length=8, validators=[phone_validator])
    birth_date = models.DateField(validators=[validate_birth_date])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.last_name} {self.first_name}"

    class Meta:
        verbose_name = "Patient"
        verbose_name_plural = "Patients"

# ---------- Specialty ----------
class Specialty(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Specialty"
        verbose_name_plural = "Specialties"

    def __str__(self):
        return self.name