from rest_framework import serializers
from .models import Producto
from categorias.serializers import CategoriaSerializer
from proveedores.serializers import ProveedorSerializer

class ProductoSerializer(serializers.HyperlinkedModelSerializer):
    categoria = serializers.HyperlinkedRelatedField(
        view_name='categoria-detail',
        read_only=True
    )
    proveedor = serializers.HyperlinkedRelatedField(
        view_name='proveedor-detail',
        read_only=True
    )

    class Meta:
        model = Producto
        fields = ['url', 'id', 'sku', 'nombre', 'categoria', 'proveedor', 'precio', 'stock_actual']
