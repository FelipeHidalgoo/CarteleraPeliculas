from django.contrib import admin
from .models import Genero, Pelicula

# Configuración avanzada para el Género
class GeneroAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre') # Muestra ID y Nombre en columnas
    search_fields = ('nombre',)     # Permite buscar géneros por texto

# Configuración avanzada para Película
class PeliculaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'duracion', 'genero') # Columnas visibles
    list_filter = ('genero',)   # Agrega un filtro lateral derecho por género
    search_fields = ('titulo',) # Agrega barra de búsqueda arriba
    list_editable = ('duracion', 'genero') # ¡Permite editar rápido sin entrar al detalle!
    list_per_page = 10 # Paginación en el admin

# Registramos las clases con su configuración
admin.site.register(Genero, GeneroAdmin)
admin.site.register(Pelicula, PeliculaAdmin)