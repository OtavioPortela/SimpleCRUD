from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Cliente(models.Model):
    
    nome = models.CharField(max_length= 50, blank=False)
    idade = models.IntegerField()
    pontos = models.IntegerField(validators= [ MinValueValidator(0) , MaxValueValidator(10)])
    
    def __str__(self):
        return self.nome