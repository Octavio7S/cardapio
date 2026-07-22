from django.test import TestCase
from django.urls import reverse

from .models import Product
from restaurants.models import Restaurant

class MenuViewsTest(TestCase):
    def setUp(self):
        self.restaurant = Restaurant.objects.create(
            name='Lanchonete Teste',
            whatsapp='11999999999',
            slug='lanchonete-teste',
            logo='menu/covers/logo/test.png'
        )
        self.product = Product.objects.create(
            name='X-Burguer',
            description='Teste simples',
            price='19.90',
            restaurant=self.restaurant,
            available=True,
            has_stock_control=True,
            stock=10,
        )

    def test_institutional_home_renders(self):
        response = self.client.get(reverse('institutional_home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'menu/institutional_home.html')

    def test_restaurants_list_contains_restaurant(self):
        response = self.client.get(reverse('restaurants_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.restaurant.name)

    def test_home_shows_available_product(self):
        response = self.client.get(reverse('home', args=[self.restaurant.slug]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.product.name)
