from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, RegexValidator
from django.db import models
from django.utils import timezone


def validate_past_date(value):
    """Méthode 1 : la date doit être antérieure à la date du jour."""
    if value >= timezone.localdate():
        raise ValidationError("La date de naissance doit être antérieure à la date du jour.")


class User(AbstractUser):
    pass


class Specialty(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        verbose_name_plural = "specialties"

    def __str__(self):
        return self.name


class Doctor(User):
    license_number = models.CharField(
        max_length=6,
        unique=True,
        validators=[MinLengthValidator(6)],
    )
    phone = models.CharField(
        max_length=8,
        validators=[RegexValidator(r'^\d{8}$', "Le téléphone doit contenir exactement 8 chiffres.")],
    )
    specialties = models.ManyToManyField(Specialty, related_name='doctors')

    class Meta:
        verbose_name = "Doctor"
        verbose_name_plural = "Doctors"

    def __str__(self):
        return f"Dr. {self.get_full_name() or self.username}"


class Patient(User):
    national_id = models.CharField(
        max_length=8,
        unique=True,
        validators=[RegexValidator(r'^\d{8}$', "Le CIN doit contenir exactement 8 chiffres.")],
    )
    phone = models.CharField(
        max_length=8,
        validators=[RegexValidator(r'^\d{8}$', "Le téléphone doit contenir exactement 8 chiffres.")],
    )
    birth_date = models.DateField(validators=[validate_past_date])

    class Meta:
        verbose_name = "Patient"
        verbose_name_plural = "Patients"

    def __str__(self):
        return f"Patient : {self.get_full_name() or self.username}"

    def clean(self):
        """Méthode 2 : validation de la date de naissance dans clean()."""
        super().clean()
        if self.birth_date and self.birth_date >= timezone.localdate():
            raise ValidationError(
                {'birth_date': "La date de naissance doit être antérieure à la date du jour."}
            )
