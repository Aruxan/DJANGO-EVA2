from rest_framework import serializers
from .models import Bodega

class BodegaSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Bodega
        fields = ['url', 'id', 'nombre', 'ubicacion']
