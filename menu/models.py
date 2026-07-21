from django.db import models

# Create your models here.

class Restaurant(models.Model): 
    name = models.CharField(max_length=70)
    whatsapp = models.CharField(max_length=20)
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

    image = models.ImageField(
        upload_to='menu/covers/%Y/%m/%d/', 
        null=True, 
        blank=True,
    )
    
    description = models.TextField(blank=True)
    available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    has_stock_control = models.BooleanField(default=False)
    stock = models.IntegerField(null=True, blank=True)


    def is_available(self):
        if not self.available:
            return False
    
        if self.has_stock_control:
            if self.stock is None or self.stock <= 0:
                return False
        
        return True


    def __str__(self) -> str:
        return self.name


class Order(models.Model):
    restaurant = models.ForeignKey(
        Restaurant, on_delete=models.CASCADE
    )

    client_name = models.CharField(max_length=100)
    client_whatsapp = models.CharField(max_length=20)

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
        return self.client_name


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    unit_price = models.DecimalField(max_digits=8, decimal_places=2)

    def get_total_price(self):
        return self.quantity * self.unit_price