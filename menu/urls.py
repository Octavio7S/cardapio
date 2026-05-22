# Criar as urls do app aqui
# ligar com views
from django.urls import path
from . import views

urlpatterns = [
    path('', views.institutional_home, name='institutional_home'),
    path('<slug:restaurant_slug>/', views.home, name='home')
]
