import random

from django.db.models.signals import pre_delete
from django.dispatch import receiver

from torta_app.models import Baker, Cake


@receiver(pre_delete, sender=Baker)
def cake_assignment_on_delete(sender, instance, **kwargs):
    cakes = Cake.objects.filter(baker=instance)
    other_bakers = Baker.objects.filter(id != instance.id).all()

    for cake in cakes:
        baker = random.choice(other_bakers)
        cake.baker = baker
        cake.save()