from django.db import models

# Create your models here.
class Publicacao(models.Model):
    titulo = models.CharField(max_length=200)

    def __str__(self):
        return self.titulo

class Artigo(models.Model):
    descricao = models.TextField()
    publicacoes = models.ManyToManyField(Publicacao) # relação N:N

    def __str__(self):
        return self.descricao[:50]