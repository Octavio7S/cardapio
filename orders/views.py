from django.shortcuts import render
from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db.models import Q

from .models import OrderItem, Order
from menu.models import Product
from restaurants.models import Restaurant


def success(request):
    return render(request, 'orders/success.html')

def checkout(request):
    order_id = request.session.get("order_id")
    if not order_id:
        return redirect('cart')

    order = get_object_or_404(Order, id=order_id)
    items = order.orderitem_set.all()

    if not items.exists():
        del request.session['order_id']
        return redirect('cart')

    if request.method == 'POST':
        order.client_name = request.POST.get('name')
        order.client_whatsapp = request.POST.get('whatsapp')
        order.client_address = request.POST.get('address')
        order.payment_method = request.POST.get('payment_method')
        order.status = 'pending'
        order.save()

        del request.session['order_id']
        return redirect('success')

    return render(request, 'orders/checkout.html', {
        'order': order,
        'items': items
    })



def increase_quantity(request, product_id):
    order_id = request.session.get("order_id")
    if not order_id:
        return redirect('cart')

    order = get_object_or_404(Order, id=order_id)
    order_item = get_object_or_404(OrderItem, order=order, product__id=product_id)

    order_item.quantity += 1
    order_item.save()

    return redirect('cart')

def decrease_quantity(request, product_id):
    order_id = request.session.get("order_id")
    if not order_id:
        return redirect('cart')

    order = get_object_or_404(Order, id=order_id)
    order_item = get_object_or_404(OrderItem, order=order, product__id=product_id)

    if order_item.quantity > 1:
        order_item.quantity -= 1
        order_item.save()
    else:
        order_item.delete()

    return redirect('cart')

def remove_from_cart(request, product_id):
    order_id = request.session.get("order_id")
    if not order_id:
        return redirect('cart')

    order = get_object_or_404(Order, id=order_id)
    order_item = get_object_or_404(OrderItem, order=order, product__id=product_id)

    if order_item.quantity > 1:
        order_item.quantity -= 1
        order_item.save()
    else:
        order_item.delete()

    return redirect('cart')

def add_to_cart(request, product_id):

    restaurant = get_object_or_404(Restaurant, product__id=product_id)
    product = get_object_or_404(Product, id=product_id, available=True)
    order_id = request.session.get("order_id")
    
    if order_id:
        order = Order.objects.filter(id=order_id, restaurant=restaurant).first()
    else:
        order = None


    if order is None:
        order = Order.objects.create(restaurant=restaurant)
        request.session['order_id'] = order.id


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
    # Exibir os itens do carrinho
    order_id = request.session.get("order_id")

    if not order_id:
        return render(request, 'orders/cart.html', {
            'items': [],
        })

    if order_id:
        order = get_object_or_404(Order, id=order_id)
    else:
        order = None

    if order is None:
        return render(request, 'orders/cart.html', {
            'items': [],
        })

    items = order.orderitem_set.all()

    if items is None or len(items) == 0:
        del request.session['order_id']

        return render(request, 'orders/cart.html', {
            'order': order,
            'items': []
        })

    return render(request, 'orders/cart.html', {
        'order': order,
        'items': items
    })

