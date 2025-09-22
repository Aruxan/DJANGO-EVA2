from rest_framework import serializers
from .models import Proveedor

class ProveedorSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Proveedor
        fields = ['url', 'id', 'razon_social', 'rut', 'email', 'telefono']
