from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import RegionTuristica, TourExpedicion

admin.site.site_header = 'EcoRutas Chile - Panel de Control'
admin.site.site_title = 'EcoRutas Chile Admin'
admin.site.index_title = 'Gestión Operativa de Recursos y Servicios'

@admin.register(RegionTuristica)
class RegionTuristicaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'clima_predominante')
    search_fields = ('nombre', 'clima_predominante')

@admin.register(TourExpedicion)
class TourExpedicionAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'titulo', 'region', 'tarifa_persona', 'cupos_disponibles', 'estado', 'activo')
    list_filter = ('region', 'estado', 'activo')
    search_fields = ('codigo', 'titulo', 'descripcion')
    list_editable = ('tarifa_persona', 'cupos_disponibles', 'estado', 'activo')
    fieldsets = (
        ('Información Principal', {
            'fields': ('codigo', 'titulo', 'region', 'descripcion')
        }),
        ('Detalles Económicos y Operativos', {
            'fields': ('tarifa_persona', 'cupos_disponibles', 'estado', 'activo')
        }),
        ('Multimedia', {
            'fields': ('imagen',)
        }),
    )