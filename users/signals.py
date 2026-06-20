from django.db.models.signals import post_save
from django.dispatch import receiver
from users.models import User
from medical.models import MedicalProfile

@receiver(post_save, sender=User)
def create_medical_profile(sender, instance, created, **kwargs):
    if created:
        MedicalProfile.objects.create(user=instance)
