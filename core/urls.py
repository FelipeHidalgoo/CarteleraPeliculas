from django.urls import path
from .views import home, crear_pelicula, modificar_pelicula, eliminar_pelicula, eliminar_poster

urlpatterns = [
    path('', home, name='home'),
    path('crear/', crear_pelicula, name='crear_pelicula'),
    path('modificar/<id>/', modificar_pelicula, name='modificar_pelicula'),
    path('eliminar/<id>/', eliminar_pelicula, name='eliminar_pelicula'),
    path('eliminar_poster/<id>/', eliminar_poster, name='eliminar_poster'),
]