from django.urls import path
from . import views

urlpatterns = [
    path('restaurants/<slug:restaurant_slug>/dashboard/', views.restaurant_dashboard, name='restaurant_dashboard'),
    path('restaurants/new/', views.restaurant_create, name='restaurant_create'),
]