from django.urls import path
from . import views

urlpatterns = [
    path('', views.institutional_home, name='institutional_home'),
    path('restaurants/', views.restaurants_list, name='restaurants_list'),
    path('<slug:restaurant_slug>/', views.home, name='home')
]
