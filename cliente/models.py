from django.db import models # type: ignore

# Create your models here.
class Cliente(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField()
    foto = models.ImageField(upload_to='fotos/')

    def __str__(self):
        return self.nome
    

    