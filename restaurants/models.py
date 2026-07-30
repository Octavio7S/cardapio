from django.db import models
from django.contrib.auth.models import User

class Restaurant(models.Model): 

    owner = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
    )

    name = models.CharField(max_length=70)
    whatsapp = models.CharField(max_length=20)
    logo = models.ImageField(upload_to='menu/covers/logo/%Y/%m/%d/')
    slug = models.SlugField(unique=True)

    def __str__(self) -> str:
        return self.name


