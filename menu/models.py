from django.db import models

# Create your models here.

class Restaurant(models.Model): 
    name = models.CharField(max_length=70)
    whatsapp = models.CharField(max_length=20)
    endereco = models.CharField(max_length=70)
    logo = models.ImageField(upload_to='menu/covers/logo/%Y/%m/%d/')
    slug = models.SlugField(unique=True)

    def __str__(self) -> str:
        return self.name


class Category(models.Model):
    name = models.CharField(max_length=70)
    restaurant = models.ForeignKey(
        Restaurant, on_delete=models.CASCADE
    )

    def __str__(self) -> str:
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=70)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    restaurant = models.ForeignKey(
        Restaurant, on_delete=models.CASCADE
    )
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True, blank=True
    )

    image = models.ImageField(upload_to='menu/covers/%Y/%m/%d/')
    description = models.TextField()
    available = models.BooleanField(default=True)
    position = models.PositiveIntegerField(default=0)

    def __str__(self) -> str:
        return self.name


class Order(models.Model):
    client_name = models.CharField(max_length=100)
    client_whatsapp = models.CharField(max_length=20)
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
        default='pending'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    restaurant = models.ForeignKey(
        Restaurant, on_delete=models.CASCADE
    )
    total = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self) -> str:
        return self.client_name


class ItemOrder(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=8, decimal_places=2)