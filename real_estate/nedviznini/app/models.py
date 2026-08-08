from django.db import models
from django.contrib.auth.models import User


# Create your models here.

# Агентите кои се задолжени за продажба во агенцијата се карактеризираат
# со име и презиме, телефон за контакт, линк до нивен профил од LinkedIn,
# број на извршени продажби до сега и email адреса.
class Agent(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name_surname = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    linkedin = models.URLField(max_length=100)
    properties_sold = models.IntegerField(default=0)
    email = models.EmailField()

    def __str__(self):
        return self.name_surname


# Секоја недвижност која може да се огласи за продавање се карактеризира со име,
# опис на локацијата каде се наоѓа, површина која ја зафаќа,
# датум кога е објавена за продавање, фотографија, информација дали некој
# е резервирана и информација дали е веќе можеби продадена.

class Feature(models.Model):
    name = models.CharField(max_length=100)
    price = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.name} - {self.price}"


class Nedviznost(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    area = models.DecimalField(max_digits=12, decimal_places=2)
    date = models.DateField()
    image = models.ImageField(upload_to='images/')
    reserved = models.BooleanField(default=False)
    sold = models.BooleanField(default=False)
    features = models.ManyToManyField(Feature, related_name='nedviznosti', blank=True)
    agent = models.ManyToManyField(Agent, related_name='nedviznosti', blank=True)

    def total_price(self):
        return sum(feature.price for feature in self.features.all())

    def __str__(self):
        return self.name

# Еден агент може да биде одговорен за повеќе недвижности, а една недвижност може да ја нудат повеќе агенти.
