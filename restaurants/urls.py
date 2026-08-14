from django.urls import path
from . import views

urlpatterns = [
    path('restaurants/logout/', views.restaurant_logout, name='restaurant_logout'),
    path('restaurants/login/', views.restaurant_login, name='restaurant_login'),
    path('orders/<int:order_id>/update_status/', views.update_order_status, name='update_order_status'),
    path('restaurants/<slug:restaurant_slug>/kitchen/', views.kitchen_dashboard, name='kitchen_dashboard'),
    path('orders/<int:order_id>/accept/', views.accept_order, name='accept_order'),
    path('restaurants/<slug:restaurant_slug>/orders/', views.restaurant_orders, name='restaurant_orders'),
    path('restaurants/<slug:restaurant_slug>/dashboard/', views.restaurant_dashboard, name='restaurant_dashboard'),
    path('restaurants/new/', views.restaurant_create, name='restaurant_create'),
]