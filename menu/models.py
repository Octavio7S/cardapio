from django.db import models
from restaurants.models import Restaurant

# Create your models here.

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
