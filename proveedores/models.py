from django.db import models

class Proveedor(models.Model):
    razon_social = models.CharField(max_length=200)
    rut = models.CharField(max_length=20)
    email = models.EmailField()
    telefono = models.CharField(max_length=20)

    def __str__(self):
        return self.razon_social
