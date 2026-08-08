from django.contrib.auth.models import User
from django.db import models

# Create your models here.
# Секоја торта има име, цена, тежина, опис и слика.

# Секој од овие корисници има име, презиме, телефон за контакт и email адреса
class Baker(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)

    def __str__(self):
        return f"{self.name} - {self.surname}"

class Cake(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    weight = models.IntegerField()
    description = models.TextField()
    image = models.ImageField(upload_to='images/')
    baker = models.ForeignKey(Baker, on_delete=models.CASCADE, related_name='cakes')

    def __str__(self):
        return self.name

