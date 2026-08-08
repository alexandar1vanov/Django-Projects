from django.contrib.auth.models import User
from django.db import models


# Create your models here.

# Уметничко дело: наслов, датум на создавање, слика.
#
# Уметник: име (и презиме), уметнички стил (impressionism, pop art, graffiti).
#
# Изложба: наслов, датум на почеток, датум на завршување, опис, локација.

class Artist(models.Model):
    STYLE_CHOICES = [
        ("impressionism", "Impressionism"),
        ("pop_art", "Pop Art"),
        ("graffiti", "Graffiti"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    style = models.CharField(choices=STYLE_CHOICES, max_length=100)

    def __str__(self):
        return f"{self.full_name} - {self.style}"

class Exhibition(models.Model):
    title = models.CharField(max_length=100)
    date_start = models.DateField(null=True, blank=True)
    date_end = models.DateField(null=True, blank=True)
    description = models.TextField()
    location = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.title} - {self.location}"

class Artwork(models.Model):
    title = models.CharField(max_length=100)
    date_created = models.DateField(null=True, blank=True)
    image = models.ImageField(upload_to='images/')
    exhibition = models.ForeignKey(Exhibition, on_delete=models.CASCADE, related_name='artworks')
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE, related_name='artwork')

    def __str__(self):
        return f"{self.title} - {self.artist.full_name}"
