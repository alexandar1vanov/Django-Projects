from django.contrib.auth.models import User
from django.db import models

# Create your models here.
# Секое патување има место на патување, цена, времетраење и слика.

# Секој од овие корисници има име, презиме, телефон за контакт, и email адреса.

class TourGuide(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    email = models.EmailField()

    def __str__(self):
        return self.name

class Travel(models.Model):
    place = models.CharField(max_length=100)
    price = models.PositiveIntegerField()
    duration = models.PositiveIntegerField()
    image = models.ImageField(upload_to='images/')
    tour_guide = models.ForeignKey(TourGuide, on_delete=models.CASCADE)

    def __str__(self):
        return self.place


