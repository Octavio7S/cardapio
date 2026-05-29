from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db.models import Q

from .models import Restaurant, Product, OrderItem, Order
from .forms import RestaurantForm

def add_to_cart(request, product_id):

    restaurant = get_object_or_404(Restaurant, product__id=product_id)
    product = get_object_or_404(Product, id=product_id, available=True)
    order = Order.objects.last()


    order_item, created = OrderItem.objects.get_or_create(
        order=order,
        product=product,
        unit_price=product.price,
    )

    if not created:
        order_item.quantity += 1
        order_item.save()


    return redirect('cart')
  

def cart(request):
    # Aqui você pode implementar a lógica para exibir os itens do carrinho
    order = Order.objects.last()

    items = order.orderitem_set.all()

    return render(request, 'menu/cart.html', {
        'order': order,
        'items': items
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
    })


def restaurant_create(request):
    if request.method == 'POST':
        form = RestaurantForm(request.POST, request.FILES)
        if form.is_valid():
            restaurant = form.save()
            return redirect('home', restaurant_slug=restaurant.slug)
    else:
        form = RestaurantForm()

    return render(request, 'menu/restaurant_form.html', {
        'form': form,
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
