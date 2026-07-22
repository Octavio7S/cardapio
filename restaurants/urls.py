from django.urls import path
from . import views

urlpatterns = [
    path('restaurants/new/', views.restaurant_create, name='restaurant_create'),
]