from django.db import models

class flor(models.Model):
    tipo = models.CharField(max_length=100)
    preco = models.DecimalField(max_digits=8, decimal_places= 2)
    quantidade = models.IntegerField()
    


