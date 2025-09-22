from django.contrib import admin
from .models import Producto

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'sku', 'categoria', 'proveedor', 'precio', 'stock_actual')
    search_fields = ('nombre', 'sku')
    list_filter = ('categoria', 'proveedor')
