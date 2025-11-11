from django.urls import path # type: ignore
from . import views

urlpatterns = [
    path('', views.listaClientes, name='lista'),
    path('novo/', views.novoCliente, name='novo'),
    path('editar/<int:id>/', views.editarCliente, name='editar'),
    path('excluir/<int:id>/', views.excluirCliente, name='excluir'),
]

