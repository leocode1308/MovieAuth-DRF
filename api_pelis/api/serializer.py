from rest_framework import serializers
from .models import Pelicula, PeliculaFavorita

class PeliculaSerializer(serializers.ModelSerializer):
  class Meta:
    model = Pelicula
    # fields = ['id', 'titulo', 'imagen', 'estreno', 'resumen']
    fields = '__all__'

class PeliculaFavoritaSerializer(serializers.ModelSerializer):

  pelicula = PeliculaSerializer()

  class Meta:
    model = PeliculaFavorita
    fields = ['pelicula']