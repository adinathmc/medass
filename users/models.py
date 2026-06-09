from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    phone_number = models.CharField(max_length=15, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    gender = models.CharField(
        max_length = 10,
        choices = [('male', 'Male'), ('female', 'Female'), ('other', 'Other')],
        blank=True
    )

    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)
    
    city = models.CharField(max_length=100, blank=True)
    country = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.get_full_name()} ({self.email})"

from django.db.models.signals import post_save
from django.dispatch import receiver
from medical.models import MedicalProfile

@receiver(post_save, sender=User)
def create_medical_profile(sender, instance, created, **kwargs):
    if created:
        MedicalProfile.objects.create(user=instance)