from django.urls import path
from . import views

urlpatterns = [
    path('', views.institutional_home, name='institutional_home'),
    path('<slug:restaurant_slug>/create_category/', views.create_category, name='create_category'),
    path('<slug:restaurant_slug>/register_product/', views.register_product, name='register_product'),
    path('restaurants/', views.restaurants_list, name='restaurants_list'),
    path('<slug:restaurant_slug>/', views.home, name='home')
]
