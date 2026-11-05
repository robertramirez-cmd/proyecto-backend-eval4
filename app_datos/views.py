from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import TourExpedicion, RegionTuristica
from .forms import TourExpedicionForm

def catalogo_tours(request):
    tours_list = TourExpedicion.objects.filter(activo=True).select_related('region')
    regiones = RegionTuristica.objects.all()

    busqueda = request.GET.get('q', '')
    region_id = request.GET.get('region', '')

    if busqueda:
        tours_list = tours_list.filter(
            Q(titulo__icontains=busqueda) | 
            Q(codigo__icontains=busqueda) | 
            Q(descripcion__icontains=busqueda)
        )

    if region_id:
        tours_list = tours_list.filter(region_id=region_id)

    paginator = Paginator(tours_list, 4)
    page_number = request.GET.get('page')
    tours = paginator.get_page(page_number)

    contexto = {
        'tours': tours,
        'regiones': regiones,
        'busqueda': busqueda,
        'region_seleccionada': region_id,
    }
    return render(request, 'app_datos/catalogo.html', contexto)

def detalle_tour(request, pk):
    tour = get_object_or_404(TourExpedicion, pk=pk, activo=True)
    return render(request, 'app_datos/detalle_tour.html', {'tour': tour})

@login_required(login_url='login')
def crear_tour(request):
    if request.method == 'POST':
        form = TourExpedicionForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "¡Expedición creada exitosamente!")
            return redirect('catalogo')
    else:
        form = TourExpedicionForm()
    return render(request, 'app_datos/form_tour.html', {'form': form, 'accion': 'Crear'})

@login_required(login_url='login')
def editar_tour(request, pk):
    tour = get_object_or_404(TourExpedicion, pk=pk)
    if request.method == 'POST':
        form = TourExpedicionForm(request.POST, request.FILES, instance=tour)
        if form.is_valid():
            form.save()
            messages.success(request, "¡Expedición actualizada exitosamente!")
            return redirect('detalle_tour', pk=tour.pk)
    else:
        form = TourExpedicionForm(instance=tour)
    return render(request, 'app_datos/form_tour.html', {'form': form, 'accion': 'Actualizar'})

@login_required(login_url='login')
def eliminar_tour(request, pk):
    tour = get_object_or_404(TourExpedicion, pk=pk)
    if request.method == 'POST':
        tour.activo = False
        tour.save()
        messages.success(request, "¡Expedición desactivada (baja lógica) exitosamente!")
        return redirect('catalogo')
    return render(request, 'app_datos/eliminar_tour.html', {'tour': tour})

@login_required(login_url='login')
def agregar_al_carrito(request, pk):
    tour = get_object_or_404(TourExpedicion, pk=pk, activo=True)
    carrito = request.session.get('carrito', {})
    
    tour_id_str = str(pk)
    if tour_id_str in carrito:
        carrito[tour_id_str]['cantidad'] += 1
    else:
        carrito[tour_id_str] = {
            'titulo': tour.titulo,
            'tarifa': float(tour.tarifa_persona),
            'cantidad': 1,
            'imagen': tour.imagen.url if tour.imagen else ''
        }
    
    request.session['carrito'] = carrito
    messages.success(request, f"¡'{tour.titulo}' agregado a tu canasta de viaje!")
    return redirect('catalogo')

@login_required(login_url='login')
def ver_carrito(request):
    carrito = request.session.get('carrito', {})
    total_general = sum(item['tarifa'] * item['cantidad'] for item in carrito.values())
    return render(request, 'app_datos/carrito.html', {'carrito': carrito, 'total_general': total_general})

@login_required(login_url='login')
def eliminar_del_carrito(request, pk):
    carrito = request.session.get('carrito', {})
    tour_id_str = str(pk)
    if tour_id_str in carrito:
        del carrito[tour_id_str]
        request.session['carrito'] = carrito
        messages.success(request, "Expedición eliminada de la canasta.")
    return redirect('ver_carrito')

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"¡Bienvenido de nuevo, {user.username}!")
            return redirect('catalogo')
    else:
        form = AuthenticationForm()
    return render(request, 'app_datos/login.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.info(request, "Has cerrado sesión correctamente.")
    return redirect('catalogo')