from django.shortcuts import render, redirect, get_object_or_404
from .models import Restaurant
from .forms import RestaurantForm, UserForm
from orders.models import Order, OrderItem
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from menu.models import Product, Category

@login_required
def restaurant_products(request, restaurant_slug):
    restaurant = get_object_or_404(Restaurant, slug=restaurant_slug)

    if restaurant.owner != request.user:
        return redirect('restaurant_login')

    categories = Category.objects.filter(restaurant=restaurant).order_by('name')
    products = Product.objects.filter(restaurant=restaurant).order_by('name')

    return render(request, 'restaurant/restaurant_products.html', {
        'restaurant': restaurant,
        'categories': categories,
        'products': products,
    })


@login_required
def update_order_status(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    if request.method == 'POST':
        order.status = request.POST.get('status')
        order.save()
        return redirect('kitchen_dashboard', restaurant_slug=order.restaurant.slug)

@login_required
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

    if restaurant.owner != request.user:
        return redirect('restaurant_login')

    return render(request, 'restaurant/kitchen_dashboard.html', {
        'restaurant': restaurant,
        'orders': orders,
        'restaurant_slug': restaurant_slug,
    })

@login_required
def accept_order(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    order.status = 'received'
    order.save()

    return redirect('kitchen_dashboard', restaurant_slug=order.restaurant.slug)


@login_required
def restaurant_orders(request, restaurant_slug):
    orders = Order.objects.filter(
        restaurant__slug=restaurant_slug,
        status__in=['pending']
    ).order_by('-created_at')
    restaurant = get_object_or_404(Restaurant, slug=restaurant_slug)

    if restaurant.owner != request.user:
        return redirect('restaurant_login')

    if not orders.exists():
        return render(request, 'restaurant/restaurant_orders.html', {
            'restaurant': restaurant,
            'orders': [],
            'message': 'Nenhum pedido pendente no momento.',
        })

    return render(request, 'restaurant/restaurant_orders.html', {
        'restaurant': restaurant,
        'orders': orders,
    })

@login_required
def restaurant_dashboard(request, restaurant_slug):
    restaurant = get_object_or_404(Restaurant, slug=restaurant_slug)

    if restaurant.owner != request.user:
        return redirect('restaurant_login')

    return render(request, 'restaurant/restaurant_dashboard.html', {
        'restaurant': restaurant,
    })


@login_required
def restaurant_base(request, restaurant_slug):
    restaurant = get_object_or_404(Restaurant, slug=restaurant_slug)

    if restaurant.owner != request.user:
        return redirect('restaurant_login')

    return render(request, 'restaurant/restaurant_base.html', {
        'restaurant': restaurant,
    })

def restaurant_logout(request):
    logout(request)
    return redirect('restaurant_login')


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

    if request.user.is_authenticated:
        try:
            restaurant = Restaurant.objects.get(owner=request.user)

            print("USER:", request.user)
            print("RESTAURANT:", restaurant)
            print("SLUG:", restaurant.slug)

            return redirect('restaurant_dashboard', restaurant_slug=restaurant.slug)
        except Restaurant.DoesNotExist:
            return render(request, 'restaurant/restaurant_login.html', {
                'error': 'Você não possui um restaurante associado a esta conta.'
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


def restaurant_access(request, restaurant_slug):
    restaurant = get_object_or_404(Restaurant, slug=restaurant_slug)
    
    if request.user.is_authenticated:
        if restaurant.owner == request.user:
            return redirect('restaurant_dashboard', restaurant_slug=restaurant.slug)
        else:
            return redirect('restaurant_login')

    return redirect('restaurant_login')

    if request.user != restaurant.owner:
        return redirect('restaurant_login')
    
    if not restaurant:
        return redirect('restaurant_login')
    
    
