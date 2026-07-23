from django import forms
from .models import Category, Product

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Nome da categoria'}),
        }

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'price', 'category', 'has_stock_control', 'stock']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Nome do produto'}),
            'description': forms.Textarea(attrs={'placeholder': 'Descrição do produto'}),
            'price': forms.NumberInput(attrs={'placeholder': 'Preço do produto'}),
            'category': forms.Select(),
            'has_stock_control': forms.CheckboxInput(),
            'stock': forms.NumberInput(attrs={'placeholder': 'Quantidade em estoque'}),
        }