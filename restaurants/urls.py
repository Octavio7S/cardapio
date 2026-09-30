from django.urls import path
from . import views

urlpatterns = [
    path('<slug:restaurant_slug>/products/', views.restaurant_products, name='restaurant_products'),
    path('login/', views.restaurant_login, name='restaurant_login'),
    path('logout/', views.restaurant_logout, name='restaurant_logout'),

    path('new/', views.restaurant_create, name='restaurant_create'),

    path(
        '<slug:restaurant_slug>/dashboard/',
        views.restaurant_dashboard,
        name='restaurant_dashboard'
    ),

    path(
        '<slug:restaurant_slug>/orders/',
        views.restaurant_orders,
        name='restaurant_orders'
    ),

    path(
        '<slug:restaurant_slug>/kitchen/',
        views.kitchen_dashboard,
        name='kitchen_dashboard'
    ),

    path(
        'orders/<int:order_id>/accept/',
        views.accept_order,
        name='accept_order'
    ),

    path(
        'orders/<int:order_id>/update_status/',
        views.update_order_status,
        name='update_order_status'
    ),
]