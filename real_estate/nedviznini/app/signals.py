from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver

from app.models import Nedviznost, Agent


@receiver(pre_save, sender=Nedviznost)
def update_agents(sender, instance, **kwargs):
    if not instance.pk:
        return

    old = Nedviznost.objects.filter(pk = instance.pk).first()

    if not old.sold and instance.sold:
        agenti = instance.agent.all()
        if agenti:
            for agent in agenti:
                agent.properties_sold += 1
                agent.save()