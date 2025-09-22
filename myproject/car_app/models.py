from django.db import models


class CarMake(models.Model):
    car_make_name = models.CharField(max_length=16, unique=True)

    def __str__(self):
        return self.car_make_name

class Car(models.Model):
    car_name = models.CharField(max_length=100)
    price = models.PositiveIntegerField()
    year = models.PositiveIntegerField()
    mileage = models.PositiveIntegerField()
    color = models.CharField(max_length=16)
    car_volume = models.FloatField()
    created_data = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(null=True, blank=True)

    def __str__(self):
        return self.car_name
