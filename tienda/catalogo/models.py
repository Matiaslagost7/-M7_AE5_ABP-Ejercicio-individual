from django.db import models

# Create your models here.
class Producto (models.Model):
    # Campos del modelo Producto
    nombre = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre