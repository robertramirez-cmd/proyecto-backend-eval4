from django.contrib.auth.models import Group, Permission, User
from django.test import TestCase
from rest_framework import status
from rest_framework.test import APIClient
from .models import RegionTuristica, TourExpedicion

class SistemaEcoRutasTests(TestCase):
    def setUp(self):
        self.region = RegionTuristica.objects.create(
            nombre='Region de Prueba',
            descripcion='Region utilizada en las pruebas automatizadas.',
            clima_predominante='Templado'
        )
        self.tour = TourExpedicion.objects.create(
            codigo='TST-001',
            titulo='Tour de Prueba',
            region=self.region,
            descripcion='Expedicion utilizada en las pruebas automatizadas.',
            tarifa_persona=25000,
            cupos_disponibles=10,
            estado='DISPONIBLE',
            activo=True
        )
        self.admin = User.objects.create_superuser('admin_test', 'admin_test@ecorutas.cl', 'admin12345')
        self.operador = User.objects.create_user('operador_test', 'operador_test@ecorutas.cl', 'op123456')
        grupo = Group.objects.create(name='Operador de Prueba')
        grupo.permissions.set(
            Permission.objects.filter(
                content_type__app_label='app_datos',
                codename__in=['view_regionturistica', 'view_tourexpedicion']
            )
        )
        self.operador.groups.add(grupo)
        self.cliente = APIClient()

    def autenticar(self, username, password):
        respuesta = self.cliente.post(
            '/api/token/',
            {'username': username, 'password': password},
            format='json'
        )
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.cliente.credentials(HTTP_AUTHORIZATION='Bearer ' + respuesta.data['access'])

    def test_api_sin_token_rechaza_acceso(self):
        respuesta = self.cliente.get('/api/tours/')
        self.assertEqual(respuesta.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_admin_puede_listar_tours(self):
        self.autenticar('admin_test', 'admin12345')
        respuesta = self.cliente.get('/api/tours/')
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertEqual(len(respuesta.data), 1)

    def test_admin_realiza_crud_completo(self):
        self.autenticar('admin_test', 'admin12345')
        datos = {
            'codigo': 'TST-002',
            'titulo': 'Nuevo Tour de Prueba',
            'region': self.region.id,
            'descripcion': 'Registro creado desde la API.',
            'tarifa_persona': '30000',
            'cupos_disponibles': 8,
            'estado': 'DISPONIBLE',
            'activo': True
        }
        respuesta = self.cliente.post('/api/tours/', datos, format='json')
        self.assertEqual(respuesta.status_code, status.HTTP_201_CREATED)
        tour_id = respuesta.data['id']

        respuesta = self.cliente.get('/api/tours/' + str(tour_id) + '/')
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)

        datos['titulo'] = 'Tour Actualizado desde la API'
        respuesta = self.cliente.put('/api/tours/' + str(tour_id) + '/', datos, format='json')
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertEqual(respuesta.data['titulo'], 'Tour Actualizado desde la API')

        respuesta = self.cliente.patch('/api/tours/' + str(tour_id) + '/', {'cupos_disponibles': 5}, format='json')
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertEqual(respuesta.data['cupos_disponibles'], 5)

        respuesta = self.cliente.delete('/api/tours/' + str(tour_id) + '/')
        self.assertEqual(respuesta.status_code, status.HTTP_204_NO_CONTENT)

    def test_operador_solo_puede_leer(self):
        self.autenticar('operador_test', 'op123456')
        respuesta = self.cliente.get('/api/tours/')
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)

        respuesta = self.cliente.post(
            '/api/tours/',
            {
                'codigo': 'TST-003',
                'titulo': 'Tour No Autorizado',
                'region': self.region.id,
                'descripcion': 'No deberia crearse.',
                'tarifa_persona': '20000',
                'cupos_disponibles': 4,
                'estado': 'DISPONIBLE',
                'activo': True
            },
            format='json'
        )
        self.assertEqual(respuesta.status_code, status.HTTP_403_FORBIDDEN)

    def test_no_se_elimina_region_con_tours(self):
        self.autenticar('admin_test', 'admin12345')
        respuesta = self.cliente.delete('/api/regiones/' + str(self.region.id) + '/')
        self.assertEqual(respuesta.status_code, status.HTTP_409_CONFLICT)
        self.assertTrue(RegionTuristica.objects.filter(pk=self.region.pk).exists())

    def test_region_sin_tours_se_elimina(self):
        region = RegionTuristica.objects.create(
            nombre='Region Temporal',
            descripcion='Region sin expediciones.',
            clima_predominante='Frio'
        )
        self.autenticar('admin_test', 'admin12345')
        respuesta = self.cliente.delete('/api/regiones/' + str(region.id) + '/')
        self.assertEqual(respuesta.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(RegionTuristica.objects.filter(pk=region.pk).exists())

    def test_catalogo_y_frontend_responden(self):
        respuesta = self.client.get('/')
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertContains(respuesta, '$25.000')
        respuesta = self.client.get('/api-frontend/')
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertContains(respuesta, 'Acceso a la API')
        self.assertContains(respuesta, 'Acceso clientes')
        self.assertContains(respuesta, 'admin123')

    def test_login_web_de_usuario(self):
        respuesta = self.client.get('/login/')
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        respuesta = self.client.post('/login/', {'username': 'admin_test', 'password': 'admin12345'})
        self.assertEqual(respuesta.status_code, status.HTTP_302_FOUND)
        self.assertEqual(respuesta.url, '/')

    def test_crud_web_de_tours(self):
        self.client.login(username='admin_test', password='admin12345')
        datos = {
            'codigo': 'WEB-001',
            'titulo': 'Tour Web de Prueba',
            'region': self.region.id,
            'descripcion': 'Expedicion creada desde el formulario web.',
            'tarifa_persona': '15000',
            'cupos_disponibles': 6,
            'estado': 'DISPONIBLE',
            'activo': 'on'
        }
        respuesta = self.client.post('/tour/nuevo/', datos)
        self.assertEqual(respuesta.status_code, status.HTTP_302_FOUND)
        tour = TourExpedicion.objects.get(codigo='WEB-001')

        datos['titulo'] = 'Tour Web Actualizado'
        respuesta = self.client.post('/tour/' + str(tour.id) + '/editar/', datos)
        self.assertEqual(respuesta.status_code, status.HTTP_302_FOUND)
        tour.refresh_from_db()
        self.assertEqual(tour.titulo, 'Tour Web Actualizado')

        respuesta = self.client.post('/tour/' + str(tour.id) + '/eliminar/')
        self.assertEqual(respuesta.status_code, status.HTTP_302_FOUND)
        tour.refresh_from_db()
        self.assertFalse(tour.activo)

    def test_canasta_en_sesion(self):
        self.client.login(username='admin_test', password='admin12345')
        respuesta = self.client.get('/carrito/agregar/' + str(self.tour.id) + '/')
        self.assertEqual(respuesta.status_code, status.HTTP_302_FOUND)
        self.assertIn(str(self.tour.id), self.client.session['carrito'])

        respuesta = self.client.get('/carrito/')
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertContains(respuesta, self.tour.titulo)
        self.assertContains(respuesta, '$25.000')
        self.assertContains(respuesta, 'Total General')
        self.assertContains(respuesta, 'Confirmar Reserva')

        respuesta = self.client.get('/carrito/eliminar/' + str(self.tour.id) + '/')
        self.assertEqual(respuesta.status_code, status.HTTP_302_FOUND)
        self.assertNotIn(str(self.tour.id), self.client.session['carrito'])
