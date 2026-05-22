from django.shortcuts import render
from .models import Restaurant, Product
# Create your views here.

def institutional_home(request):
    return render(request, 'menu/institutional_home.html')

def home(request, restaurant_slug):
    restaurant = Restaurant.objects.get(slug=restaurant_slug)

    products = Product.objects.filter(
        restaurant=restaurant,
        available=True
    )

    return render(request, 'menu/home.html', {
        'restaurant': restaurant,
        'products': products
    })
