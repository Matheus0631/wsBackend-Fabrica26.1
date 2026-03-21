from django.db import models

class Pokemon(models.Model):
    Name = models.CharField(max_length=100)
    Type = models.CharField(max_length=50)
    Level = models.IntegerField()

    def __str__(self):
        return self.Name

# Create your models here.
