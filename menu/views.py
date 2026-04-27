from django.shortcuts import render
from .models import Product
# Create your views here.

def home(request):
    products = Product.objects.all()
    
    return render(request, 'global/home.html', {
        'produtos': products
    })

# if quantidade > product.stock:
# ERRO.