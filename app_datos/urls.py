from django.urls import path
from . import views

urlpatterns = [
    path('', views.catalogo_tours, name='catalogo'),
    path('tour/<int:pk>/', views.detalle_tour, name='detalle_tour'),
    path('tour/nuevo/', views.crear_tour, name='crear_tour'),
    path('tour/<int:pk>/editar/', views.editar_tour, name='editar_tour'),
    path('tour/<int:pk>/eliminar/', views.eliminar_tour, name='eliminar_tour'),
    path('carrito/agregar/<int:pk>/', views.agregar_al_carrito, name='agregar_al_carrito'),
    path('carrito/', views.ver_carrito, name='ver_carrito'),
    path('carrito/eliminar/<int:pk>/', views.eliminar_del_carrito, name='eliminar_del_carrito'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('api-frontend/', views.api_tours_view, name='api_tours'),
]