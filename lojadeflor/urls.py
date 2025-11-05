from django.urls import path
from .views import *

urlpatterns = [
    path('flores/', florListView.as_view(), name= 'flor_list'),
    path('flores/<int:pk>/', florDetailView.as_view(), name= 'flor_detail'),
    path('flores/novo/', florCreateView.as_view(), name= 'flor_create'),
    path('flores/<int:pk>/editar/', florUpdateView.as_view(), name- 'flor_update'),
    path('flores/<int:pk>/excluir/', florDeleteView.as_view(), name- 'flor_delete'),
    
]