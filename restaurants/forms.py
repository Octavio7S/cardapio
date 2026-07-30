from django import forms
from .models import Restaurant
from django.contrib.auth.forms import UserCreationForm

class UserForm(UserCreationForm):
   pass


class RestaurantForm(forms.ModelForm):
    class Meta:
        model = Restaurant
        fields = ['name', 'whatsapp', 'logo', 'slug']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Nome do restaurante'}),
            'whatsapp': forms.TextInput(attrs={'placeholder': 'WhatsApp para contato'}),
            'slug': forms.TextInput(attrs={'placeholder': 'slug-unico-ex: meu-lanchonete'}),
        }
