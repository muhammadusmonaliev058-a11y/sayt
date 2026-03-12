
from django import forms
from .models import Car


class CarForm(forms.ModelForm):

    class Meta:
        model  = Car
        fields = [
            'brand',
            'model',
            'year',
            'price',
            'color',
            'mileage',
            'engine_cc',
            'horsepower',
            'fuel_type',
            'transmission',
            'condition',
            'description',
            'image',
        ]
        widgets = {
            'brand':        forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Toyota'}),
            'model':        forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Camry'}),
            'year':         forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 2022'}),
            'price':        forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 25000'}),
            'color':        forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Red'}),
            'mileage':      forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 50000'}),
            'engine_cc':    forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 2000'}),
            'horsepower':   forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 150'}),
            'fuel_type':    forms.Select(attrs={'class': 'form-control'}),
            'transmission': forms.Select(attrs={'class': 'form-control'}),
            'condition':    forms.Select(attrs={'class': 'form-control'}),
            'description':  forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Optional description...'}),
            'image':        forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }