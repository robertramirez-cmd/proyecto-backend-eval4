from django.db import models
from django.core.validators import MinValueValidator

class RegionTuristica(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField()
    clima_predominante = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre

class TourExpedicion(models.Model):
    ESTADO_CHOICES = [
        ('DISPONIBLE', 'Disponible'),
        ('SUSPENDIDO', 'Suspendido Temporalmente'),
        ('AGOTADO', 'Cupos Agotados'),
    ]

    codigo = models.CharField(max_length=20, unique=True)
    titulo = models.CharField(max_length=150)
    region = models.ForeignKey(
        RegionTuristica, 
        on_delete=models.PROTECT, 
        related_name='tours'
    )
    descripcion = models.TextField()
    tarifa_persona = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        validators=[MinValueValidator(0)]
    )
    cupos_disponibles = models.PositiveIntegerField(
        validators=[MinValueValidator(0)]
    )
    estado = models.CharField(
        max_length=20, 
        choices=ESTADO_CHOICES, 
        default='DISPONIBLE'
    )
    imagen = models.ImageField(
        upload_to='tours/', 
        blank=True, 
        null=True
    )
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"[{self.codigo}] {self.titulo}"