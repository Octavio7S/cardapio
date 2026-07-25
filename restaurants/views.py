from django.shortcuts import render, redirect, get_object_or_404
from .models import Restaurant
from .forms import RestaurantForm
from orders.models import Order, OrderItem

def restaurant_orders(request, restaurant_slug):
    orders = Order.objects.filter(restaurant__slug=restaurant_slug).order_by('-created_at')
    restaurant = get_object_or_404(Restaurant, slug=restaurant_slug)

    return render(request, 'restaurant/restaurant_orders.html', {
        'restaurant': restaurant,
        'orders': orders,
    })


def restaurant_dashboard(request, restaurant_slug):
    restaurant = get_object_or_404(Restaurant, slug=restaurant_slug)
    return render(request, 'restaurant/restaurant_dashboard.html', {
        'restaurant': restaurant,
    })


def restaurant_create(request):
    if request.method == 'POST':
        form = RestaurantForm(request.POST, request.FILES)
        if form.is_valid():
            restaurant = form.save()
            return redirect('restaurant_dashboard', restaurant_slug=restaurant.slug)
    else:
        form = RestaurantForm()

    return render(request, 'restaurant/restaurant_form.html', {
        'form': form,
    })
