# Criar as urls do app aqui
# ligar com views
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home')
]
