from django.db import models

class Time(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True, verbose_name="Descrição do Time")

    def __str__(self):
        return self.nome
    

class Pokemon(models.Model):
    Name = models.CharField(max_length=100)
    Type = models.CharField(max_length=50)
    Level = models.IntegerField()
    pokedex_id = models.IntegerField(null=True, blank=True)
    image_url = models.URLField(max_length=500, null=True, blank=True)

    time = models.ForeignKey(Time, on_delete=models.CASCADE, related_name='pokemons', null=True)

    def __str__(self):
        return self.Name
    


# Create your models here.
