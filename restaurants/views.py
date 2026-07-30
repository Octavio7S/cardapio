from django.shortcuts import render, redirect, get_object_or_404
from .models import Restaurant
from .forms import RestaurantForm, UserForm
from orders.models import Order, OrderItem
from django.contrib.auth import authenticate, login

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


def restaurant_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            try:
                restaurant = Restaurant.objects.get(owner=user)
                return redirect('restaurant_dashboard', restaurant_slug=restaurant.slug)
            except Restaurant.DoesNotExist:
                return render(request, 'restaurant/restaurant_login.html', {
                    'error': 'Você não possui um restaurante associado a esta conta.'
                })
        else:
            return render(request, 'restaurant/restaurant_login.html', {
                'error': 'Nome de usuário ou senha inválidos.'
            })

    return render(request, 'restaurant/restaurant_login.html')


def restaurant_create(request):

    if request.method == 'POST':

        user_form = UserForm(request.POST)
        restaurant_form = RestaurantForm(request.POST, request.FILES)
        
        if user_form.is_valid() and restaurant_form.is_valid():
            
            user = user_form.save()
            
            restaurant = restaurant_form.save(commit=False)
            restaurant.owner = user
            restaurant.save()
            
            return redirect('restaurant_dashboard', restaurant_slug=restaurant.slug)
    else:
        user_form = UserForm()
        restaurant_form = RestaurantForm()

    return render(request, 'restaurant/restaurant_form.html', {
        'user_form': user_form,
        'restaurant_form': restaurant_form,
    })

    ''' if request.method == 'POST':
        form = RestaurantForm(request.POST, request.FILES)
        if form.is_valid():
            restaurant = form.save()
            return redirect('restaurant_dashboard', restaurant_slug=restaurant.slug)
    else:
        form = RestaurantForm()

    return render(request, 'restaurant/restaurant_form.html', {
        'form': form,
    })'''
    
