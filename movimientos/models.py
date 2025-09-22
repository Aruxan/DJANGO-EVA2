from django.db import models
from productos.models import Producto
from bodegas.models import Bodega

class Movimiento(models.Model):
    TIPOS = [
        ("ENTRADA", "Entrada"),
        ("SALIDA", "Salida"),
        ("MERMA", "Merma"),
    ]

    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    bodega = models.ForeignKey(Bodega, on_delete=models.CASCADE)
    tipo = models.CharField(max_length=10, choices=TIPOS)
    cantidad = models.PositiveIntegerField()
    fecha = models.DateTimeField(auto_now_add=True)
    observacion = models.TextField(blank=True, null=True)

    def save(self, *args, **kwargs):
        if self.tipo == "ENTRADA":
            self.producto.stock_actual += self.cantidad
        elif self.tipo in ["SALIDA", "MERMA"]:
            if self.producto.stock_actual - self.cantidad < 0:
                raise ValueError("Stock insuficiente para esta operación")
            self.producto.stock_actual -= self.cantidad

        self.producto.save()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.tipo} - {self.producto.nombre} ({self.cantidad})"
