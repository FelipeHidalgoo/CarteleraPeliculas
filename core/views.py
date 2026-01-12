from django.shortcuts import render, redirect, get_object_or_404
from .forms import PeliculaForm
from .models import Pelicula, Genero
from django.contrib import messages
from django.core.paginator import Paginator

def home(request):
    # 1. Obtenemos los parámetros de filtro (igual que antes)
    items_per_page = int(request.GET.get('items_per_page', 5))
    busqueda = request.GET.get('q', '')
    filtro_genero = request.GET.get('genero', '')
    
    # --- NUEVO: Capturamos el parámetro de orden ---
    orden = request.GET.get('orden', '') 
    # -----------------------------------------------

    # 2. Base de la consulta
    peliculas = Pelicula.objects.all()

    # 3. Aplicamos Filtros (igual que antes)
    if busqueda:
        peliculas = peliculas.filter(titulo__icontains=busqueda)
    
    if filtro_genero:
        try:
            genero_id = int(filtro_genero)
            peliculas = peliculas.filter(genero_id=genero_id)
        except ValueError:
            pass

    # --- LÓGICA DE ORDENAMIENTO DE 3 ESTADOS ---
    if orden == 'titulo':
        peliculas = peliculas.order_by('titulo')       # A-Z
    elif orden == '-titulo':
        peliculas = peliculas.order_by('-titulo')      # Z-A
    elif orden == 'duracion':
        peliculas = peliculas.order_by('duracion')     # 0-9
    elif orden == '-duracion':
        peliculas = peliculas.order_by('-duracion')    # 9-0
    else:
        peliculas = peliculas.order_by('-id')  # Orden por defecto (más recientes)
    # ----------------------------------------

    # 4. Paginación (igual que antes)
    paginator = Paginator(peliculas, items_per_page)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    generos = Genero.objects.all()

    data = {
        'page_obj': page_obj,
        'generos': generos,
        'busqueda': busqueda,
        'filtro_genero': filtro_genero,
        'items_per_page': items_per_page,
        'orden': orden # Pasamos el orden actual al HTML para pintar el icono
    }

    return render(request, 'core/home.html', data)

def crear_pelicula(request):
    data = {
        'form': PeliculaForm(),
        'titulo_accion': 'Crear Película'
    }

    if request.method == 'POST':
        # ACÁ ESTABA EL DETALLE: Agregamos request.FILES
        formulario = PeliculaForm(request.POST, request.FILES) 
        if formulario.is_valid():
            formulario.save()
            messages.success(request, "¡Película creada correctamente!")
            return redirect('home')
        else:
            data['form'] = formulario

    return render(request, 'core/form_pelicula.html', data)

def modificar_pelicula(request, id):
    pelicula = get_object_or_404(Pelicula, id=id)
    
    # 1. Intentamos recuperar el 'next' de la URL (GET) o del Formulario (POST)
    next_url = request.GET.get('next') or request.POST.get('next')

    data = {
        'form': PeliculaForm(instance=pelicula),
        'titulo_accion': 'Modificar Película',
        'next_url': next_url # 2. Pasamos la variable al HTML para guardarla
    }

    if request.method == 'POST':
        formulario = PeliculaForm(request.POST, request.FILES, instance=pelicula)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, "¡Película modificada correctamente!")
            
            # 3. LÓGICA DE REDIRECCIÓN INTELIGENTE
            if next_url:
                return redirect(next_url) # Si hay un origen, volvemos ahí
            return redirect('home') # Si no, al inicio por defecto
            
        else:
            data['form'] = formulario

    return render(request, 'core/form_pelicula.html', data)

def eliminar_pelicula(request, id):
    pelicula = get_object_or_404(Pelicula, id=id)
    pelicula.delete()
    messages.success(request, "¡Película eliminada correctamente!") # <--- NUEVO
    return redirect('home')

# Función específica para borrar solo el poster de una película
def eliminar_poster(request, id):
    pelicula = get_object_or_404(Pelicula, id=id)
    
    if pelicula.imagen:
        pelicula.imagen.delete(save=True) # Borra el archivo físico y limpia el campo
        messages.success(request, "¡Póster eliminado correctamente!")
    
    # Nos devuelve al formulario de edición (para que veas que ya no está la foto)
    return redirect('modificar_pelicula', id=id)