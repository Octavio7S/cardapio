from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db.models import Q

from restaurants.models import Restaurant
from .models import Product, Category
from orders.models import Order, OrderItem
from django.contrib.auth.decorators import login_required

@login_required
def create_category(request, restaurant_slug):
    restaurant = get_object_or_404(Restaurant, slug=restaurant_slug)

    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')

        category = Category.objects.create(
            restaurant=restaurant,
            name=name,
        )

        return redirect('register_product', restaurant_slug=category.restaurant.slug)

    return render(request, 'menu/create_category.html')

@login_required
def register_product(request, restaurant_slug):
    restaurant = get_object_or_404(Restaurant, slug=restaurant_slug)

    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        price = request.POST.get('price')
        category_id = request.POST.get('category')
        has_stock_control = request.POST.get('has_stock_control') == 'on'
        stock = request.POST.get('stock') if has_stock_control else None

        category = get_object_or_404(Category, id=category_id)

        product = Product.objects.create(
            restaurant=restaurant,
            name=name,
            description=description,
            price=price,
            category=category,
            has_stock_control=has_stock_control,
            stock=stock
        )

        return redirect('home', restaurant_slug=restaurant.slug)

    categories = Category.objects.filter(restaurant=restaurant).order_by('name')
    return render(request, 'menu/register_product.html', {
        'restaurant': restaurant,
        'categories': categories
    })

def institutional_home(request):
    return render(request, 'menu/institutional_home.html')


def restaurants_list(request):

    qs = Restaurant.objects.order_by('name')
    paginator = Paginator(qs, 8)
    page_number = request.GET.get('page')
    page = paginator.get_page(page_number)

    return render(request, 'menu/restaurants_list.html', {
        'page': page,
        'paginator': paginator
    })



def home(request, restaurant_slug):
    restaurant = get_object_or_404(Restaurant, slug=restaurant_slug)

    products = Product.objects.filter(
        restaurant=restaurant,
        available=True
    ).filter(
        Q(has_stock_control=False) | Q(stock__gt=0)
    ).order_by('name')

    return render(request, 'menu/home.html', {
        'restaurant': restaurant,
        'products': products
    })
