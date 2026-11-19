from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, MaxLengthValidator,RegexValidator
from django.utils import timezone
from django.core.exception import ValidatorError
# Create your models here.
class User(AbstractUser): 
    pass 





class Doctor(User):
   license_number = models.CharField(max_length=6,unique=True,validators=[MinLengthValidator(6),MaxLengthValidator(6)])
   phone = models.CharField(max_length=8)
   created_at = models.DateTimeField(auto_now_add=True)
   updated_at = models.DateTimeField(auto_now=True)
   specialties = models.ManyToManyField(
        'Specialty',
        related_name='doctors',
        blank=True,
    )


class Patient(User):
    national_id = models.CharField( max_length=8,unique=True)
    phone = models.CharField(max_length=8,validators=[phone_validator])
    birth_date = models.DateField(validators=validate_birth_date)  
    validators=[
    RegexValidator(
                regex=r'^\d{8}$',
                message="Le CIN doit être composé d'exactement 8 chiffres.",
            ),
  ],

def validate_birth_date(v):
   if v>=timezone.localdate():
      raise ValidationError("la date de naissance n'est pas valide")

created_at = models.DateTimeField(auto_now_add=True)
updated_at = models.DateTimeField(auto_now=True)





class Specialty(models.Model):
 name = models.CharField(max_length=255)
 created_at = models.DateTimeField(auto_now_add=True)
updated_at = models.DateTimeField(auto_now=True)

