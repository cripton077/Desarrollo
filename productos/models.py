

# Create your models here.
from django.db import models

from django.contrib.auth.models import User


class Producto(models.Model):
    nombre = models.CharField(max_length=50)
    precio = models.IntegerField()
    email_proveedor = models.EmailField()
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="productos",
        null=True,
        blank=True,
    )

    def __str__(self):
        return self.nombre