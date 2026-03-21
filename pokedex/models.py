from django.db import models

class Pokemon(models.Model):
    Name = models.CharField(max_length=100)
    Type = models.CharField(max_length=50)
    Level = models.IntegerField()
    pokedex_id = models.IntegerField(null=True, blank=True)
    image_url = models.URLField(max_length=500, null=True, blank=True)

    def __str__(self):
        return self.Name
    


# Create your models here.
