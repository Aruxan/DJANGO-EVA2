from rest_framework import serializers
from .models import Movimiento

class MovimientoSerializer(serializers.HyperlinkedModelSerializer):
    producto = serializers.HyperlinkedRelatedField(
        view_name='producto-detail',
        read_only=True
    )
    bodega = serializers.HyperlinkedRelatedField(
        view_name='bodega-detail',
        read_only=True
    )

    class Meta:
        model = Movimiento
        fields = ['url', 'id', 'tipo', 'cantidad', 'fecha', 'observacion', 'producto', 'bodega']
