from django import forms
from .models import Pelicula

class PeliculaForm(forms.ModelForm):

    class Meta:
        model = Pelicula
        fields = '__all__'
        
        # 1. TUS WIDGETS (Estilos visuales)
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Matrix'}),
            'sinopsis': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': '¿De qué trata la película?'}),
            'genero': forms.Select(attrs={'class': 'form-select'}), 
            'imagen': forms.FileInput(attrs={'class': 'form-control'}),
            'duracion': forms.NumberInput(attrs={'class': 'form-control', 'min': '1'}),
        }

        # 2. TUS MENSAJES DE ERROR (Traducción y Personalización)
        error_messages = {
            'titulo': {
                'required': '¡El título no puede estar vacío!',
            },
            'duracion': {
                'required': 'Por favor, indica cuánto dura la película.',
                'min_value': 'La duración debe ser mayor a 0.',
            },
            'genero': {
                'required': 'Debes seleccionar un género de la lista.',
            },
            'sinopsis': {
                'required': 'Escribe una breve descripción.',
            }
        }

    # TUS VALIDACIONES PERSONALIZADAS (Se mantienen igual)
    def clean_duracion(self):
        duracion = self.cleaned_data.get('duracion')
        if duracion is not None and duracion <= 0:
            raise forms.ValidationError("La duración debe ser mayor a 0 minutos.")
        return duracion

    def clean_titulo(self):
        titulo = self.cleaned_data.get('titulo')
        existe = Pelicula.objects.filter(titulo__iexact=titulo).exclude(pk=self.instance.pk).exists()
        if existe:
            raise forms.ValidationError("Ya existe una película registrada con este título.")
        return titulo

    def clean_imagen(self):
        imagen = self.cleaned_data.get('imagen')
        if imagen:
            if imagen.size > 3 * 1024 * 1024:
                raise forms.ValidationError("La imagen es muy pesada. El tamaño máximo es 3MB.")
            import os
            ext = os.path.splitext(imagen.name)[1]
            valid_extensions = ['.jpg', '.jpeg', '.png', '.webp']
            if not ext.lower() in valid_extensions:
                raise forms.ValidationError("Formato no soportado. Usa: JPG, JPEG, PNG o WEBP.")
        return imagen