from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .forms import florform
from .models import flor

class florListView(ListView):
    model = flor
    template_flor = 'loja/listar.html'
    context_objetc_flor = 'flores'


class florDetailView(DetailView):
    model = flor
    template_flor = 'loja/detalhe.html'
    context_objetc_flor = 'flores'  

class florCreateView(CreateView):
    model = flor
    form_class = florform
    template_flor =  'loja/form.html'
    success_url = reverse_lazy('flor_list')


class florUpdateView(UpdateView):
    model = flor
    form_class = florform
    template_flor = 'loja/form.html'
    success_url = reverse_lazy('flor_list')

class florDeleteView(DeleteView):
    model = flor
    template_flor = 'loja/confirm_delete.html'
    success_url = reverse_lazy('flor_list')
    


    