from django.db import models
from menu.models import Product
from restaurants.models import Restaurant

# Create your models here.

class Order(models.Model):
    restaurant = models.ForeignKey(
        Restaurant, on_delete=models.CASCADE
    )

    client_name = models.CharField(max_length=100, blank=True, null=True)
    client_whatsapp = models.CharField(max_length=20, blank=True, null=True)
    client_address = models.CharField(max_length=200, blank=True, null=True)

    PAYMENT_CHOICES = [
        ('pix', 'Pix'),
        ('cash', 'Dinheiro'),
        ('card', 'Cartão'),
    ]

    payment_method = models.CharField(
        max_length=10,
        choices=PAYMENT_CHOICES,
        blank=True,
        null=True
    )
    
    STATUS_CHOICES = [
        ('pending', 'Pendente'),
        ('received', 'Recebido'),
        ('preparing', 'Preparando'),
        ('ready', 'Pronto'),
        ('delivered', 'Entregue'),
    ]

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def get_total_price(self):
        total = sum(item.get_total_price() for item in self.orderitem_set.all())
        return total


    def __str__(self) -> str:
        return self.client_name if self.client_name else f"Pedido {self.id}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    unit_price = models.DecimalField(max_digits=8, decimal_places=2)

    def get_total_price(self):
        return self.quantity * self.unit_price