from django.db import models

# Create your models here.
class Libros(models.Model):
    titulo = models.CharField(max_length=150)
    fecha_publicacion = models.DateField()
    idioma = models.CharField(max_length=50)
    paginas = models.CharField(max_length=500)
    editorial = models.ForeignKey('Editorial', on_delete=models.CASCADE)
    autor = models.ForeignKey('Autor', on_delete=models.CASCADE)
    categoria = models.ForeignKey('Categoria', on_delete=models.CASCADE)

    def __str__(self):
        return self.titulo
    
class Autor(models.Model):
    autor = models.CharField(max_length=150)

    def __str__(self):
        return self.autor

class Categoria(models.Model):
    nombre = models.CharField(max_length=200)

    def __str__(self):
        return self.nombre 


class Editorial(models.Model):
    nombre = models.CharField(max_length=300)

    def __str__(self):
        return self.nombre 