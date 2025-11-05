from django import forms, Modelform
from .models import flor

class florform(forms.Modelform):
    class Meta: 
        model = flor
        field =  ['flor_tipo', 'preco', 'quantidade']