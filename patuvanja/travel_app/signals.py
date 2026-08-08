from random import random

from django.db.models.signals import pre_delete
from django.dispatch import receiver

from travel_app.models import Travel, TourGuide


# Кога се брише турситичкиот водач, неговите дестинации по случаен избор се додаваат на остатите туристички водачи
@receiver(pre_delete, sender=TourGuide)
def travel_aquire(sender, instance, **kwargs):
    travels = Travel.objects.filter(tour_guide=instance)
    other_guides = TourGuide.objects.filter(id != instance.id).all()

    for travel in travels:
        guide = random.choice(other_guides)
        travel.tour_guide = guide
        travel.save()
