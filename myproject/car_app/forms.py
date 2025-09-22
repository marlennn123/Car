from .models import Car
from django import forms


class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = ['car_name', 'price', 'year', 'mileage',
                  'color', 'car_volume', 'image']