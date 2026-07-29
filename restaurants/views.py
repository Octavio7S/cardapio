from django.shortcuts import render, redirect, get_object_or_404
from .models import Restaurant
from .forms import RestaurantForm
from orders.models import Order, OrderItem

def update_order_status(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    if request.method == 'POST':
        order.status = request.POST.get('status')
        order.save()
        return redirect('kitchen_dashboard', restaurant_slug=order.restaurant.slug)

def kitchen_dashboard(request, restaurant_slug):
    restaurant = get_object_or_404(Restaurant, slug=restaurant_slug)

    orders = Order.objects.filter(
        restaurant=restaurant,
        status__in=[
            'received',
            'preparing',
            'ready',
            'delivered',
        ]
    ).order_by('-created_at')


    return render(request, 'restaurant/kitchen_dashboard.html', {
        'orders': orders,
        'restaurant_slug': restaurant_slug,
    })


def accept_order(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    order.status = 'received'
    order.save()

    return redirect('kitchen_dashboard', restaurant_slug=order.restaurant.slug)


def restaurant_orders(request, restaurant_slug):
    orders = Order.objects.filter(
        restaurant__slug=restaurant_slug,
        status__in=['pending']
    ).order_by('-created_at')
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
