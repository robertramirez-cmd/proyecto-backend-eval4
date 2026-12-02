from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission, User
from app_datos.models import RegionTuristica, TourExpedicion

class Command(BaseCommand):
    help = 'Pobla la base de datos con regiones, tours, usuarios y grupos para la evaluación.'

    def handle(self, *args, **kwargs):
        self.stdout.write("Iniciando carga de datos iniciales...")

        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@ecorutas.cl', 'admin123')

        grupo, _ = Group.objects.get_or_create(name='Operador')
        permisos = Permission.objects.filter(
            content_type__app_label='app_datos',
            codename__in=['view_regionturistica', 'view_tourexpedicion']
        )
        grupo.permissions.set(permisos)

        operador, _ = User.objects.get_or_create(
            username='operador',
            defaults={'email': 'operador@ecorutas.cl'}
        )
        operador.set_password('op123456')
        operador.is_staff = False
        operador.is_superuser = False
        operador.save()
        operador.groups.set([grupo])

        regiones_data = [
            ("Zona Norte", "Desiertos, cielos prístinos y salares altiplánicos.", "Desértico"),
            ("Zona Centro", "Valles vitivinícolas, cordillera y reservas naturales.", "Mediterráneo"),
            ("Zona Sur", "Lagos, volcanes milenarios y bosques templados lluviosos.", "Oceánico Templado"),
            ("Zona Austral", "Glaciares gigantescos, fiordos y campos de hielo.", "Subpolar / Frío")
        ]

        regiones_objs = []
        for nombre, desc, clima in regiones_data:
            reg, created = RegionTuristica.objects.get_or_create(
                nombre=nombre, 
                defaults={'descripcion': desc, 'clima_predominante': clima}
            )
            regiones_objs.append(reg)

        tours_data = [
            ("NOR-01", "Trekking por el Salar de Atacama", regiones_objs[0], 45000, 15, 'DISPONIBLE'),
            ("NOR-02", "Ascenso al Volcán Lascar", regiones_objs[0], 65000, 10, 'DISPONIBLE'),
            ("CEN-01", "Ruta del Vino y Cordillera en Cajón del Maipo", regiones_objs[1], 35000, 20, 'DISPONIBLE'),
            ("CEN-02", "Trekking Parque Nacional La Campana", regiones_objs[1], 28000, 25, 'DISPONIBLE'),
            ("SUR-01", "Navegación Río Petrohué y Saltos", regiones_objs[2], 50000, 12, 'DISPONIBLE'),
            ("SUR-02", "Expedición Bosque Encantado Cochamó", regiones_objs[2], 55000, 8, 'DISPONIBLE'),
            ("AUS-01", "Caminata sobre Hielo Glaciar Grey", regiones_objs[3], 120000, 6, 'DISPONIBLE'),
            ("AUS-02", "Navegación Glaciares Balmaceda y Serrano", regiones_objs[3], 95000, 14, 'DISPONIBLE'),
        ]

        for codigo, titulo, region, tarifa, cupos, estado in tours_data:
            TourExpedicion.objects.get_or_create(
                codigo=codigo,
                defaults={
                    'titulo': titulo,
                    'region': region,
                    'descripcion': f"Experiencia guiada de ecoturismo en {region.nombre}.",
                    'tarifa_persona': tarifa,
                    'cupos_disponibles': cupos,
                    'estado': estado,
                    'activo': True
                }
            )

        self.stdout.write(self.style.SUCCESS("¡Base de datos poblada exitosamente!"))
