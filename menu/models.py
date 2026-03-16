from django.db import models

# Create your models here.

class Restaurant(models.Model): 
    name = models.CharField(max_length=70)
    whatsapp = models.CharField(max_length=20)
    endereco = models.CharField(max_length=70)
    logo = models.ImageField()
    slug = models.SlugField(unique=True)


class Category(models.Model):
    name = models.CharField(max_length=70)
    restaurant = models.ForeignKey(
        Restaurant, on_delete=models.CASCADE
    )


class Product(models.Model):
    name = models.CharField(max_length=70)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    restaurant = models.ForeignKey(
        Restaurant, on_delete=models.CASCADE
    )
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True
    )

    image = models.ImageField(upload_to='menu/covers/%Y/%m/%d/')
    description = models.TextField()
    available = models.BooleanField(default=True)
    position = models.PositiveIntegerField(default=0)


class Order(models.Model):
    client_name = models.CharField(max_length=100)
    client_whatsapp = models.CharField(max_length=20)
    status = models.CharField(max_length=20)
    data = models.DateTimeField(auto_now_add=True)

    restaurant = models.ForeignKey(
        Restaurant, on_delete=models.CASCADE
    )


class ItemOrder(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()