from rest_framework import serializers
from .models import RegionTuristica, TourExpedicion

class RegionTuristicaSerializer(serializers.ModelSerializer):
    class Meta:
        model = RegionTuristica
        fields = [
            'id', 'nombre', 'descripcion', 'clima_predominante'
        ]

class TourExpedicionSerializer(serializers.ModelSerializer):
    region_nombre = serializers.CharField(source='region.nombre', read_only=True)
    estado_display = serializers.CharField(source='get_estado_display', read_only=True)

    class Meta:
        model = TourExpedicion
        fields = [
            'id', 'codigo', 'titulo', 'region', 'region_nombre',
            'descripcion', 'tarifa_persona', 'cupos_disponibles',
            'estado', 'estado_display', 'imagen', 'activo', 'fecha_creacion'
        ]
        read_only_fields = ['fecha_creacion']
