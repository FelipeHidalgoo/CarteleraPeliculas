from django.db import models

class Genero(models.Model):
    nombre = models.CharField(max_length=50, verbose_name="Nombre del Género")
    def __str__(self): return self.nombre
    class Meta: verbose_name = "Género"; verbose_name_plural = "Géneros"

class Pelicula(models.Model):
    titulo = models.CharField(max_length=100, verbose_name="Título de la Película")
    duracion = models.IntegerField(verbose_name="Duración (minutos)")
    sinopsis = models.TextField(verbose_name="Sinopsis", null=True, blank=True)
    genero = models.ForeignKey(Genero, on_delete=models.CASCADE, verbose_name="Género")

    # null=True, blank=True significa que la foto es OPCIONAL 
    imagen = models.ImageField(upload_to='peliculas/', null=True, blank=True, verbose_name="Póster")

    def __str__(self): return self.titulo
    class Meta: verbose_name = "Película"; verbose_name_plural = "Películas"