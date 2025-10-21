from rest_framework import serializers
from .models import * 


class LibroSerializers(serializers.ModelSerializer):
    class Meta: 
        model = Libros
        fields = '__all__'


class AutorSerializers(serializers.ModelSerializer):
    class Meta: 
        model = Autor
        fields = '__all__'


class CategoriaSerializers(serializers.ModelSerializer):
    class Meta: 
        model = Categoria
        fields = '__all__'


class EditorialSerializers(serializers.ModelSerializer):
    class Meta: 
        model = Editorial
        fields = '__all__'
