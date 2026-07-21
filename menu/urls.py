# Criar as urls do app aqui
# ligar com views
from django.urls import path
from . import views

urlpatterns = [
    path('checkout/', views.checkout, name='checkout'),
    path('cart/decrease/<int:product_id>/', views.decrease_quantity, name='decrease_quantity'),
    path('cart/increase/<int:product_id>/', views.increase_quantity, name='increase_quantity'),
    path('cart/remove/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart, name='cart'),
    path('', views.institutional_home, name='institutional_home'),
    path('restaurants/', views.restaurants_list, name='restaurants_list'),
    path('restaurants/new/', views.restaurant_create, name='restaurant_create'),
    path('<slug:restaurant_slug>/', views.home, name='home')
]
