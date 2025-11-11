from django.shortcuts import render, redirect, get_object_or_404 # type: ignore
from .models import Cliente
from .forms import ClienteForm

def listaClientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'listar.html', {'clientes': clientes})

def novoCliente(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('lista')
    else:
        form = ClienteForm()
    return render(request, 'form.html', {'form': form, 'titulo': 'Novo Usuário'})

def editarCliente(request, id):
    cliente = get_object_or_404(Cliente, pk=id)
    if request.method == 'POST':
        form = ClienteForm(request.POST, request.FILES, instance=cliente)
        if form.is_valid():
            form.save()
            return redirect('lista')
    else:
        form = ClienteForm(instance=cliente)
    return render(request, 'form.html', {'form': form, 'titulo': 'Editar Cliente'})

'''
def excluirCliente(request, id):
    cliente = get_object_or_404(Cliente, pk=id)
    cliente.delete()
    return redirect('lista')
'''
def excluirCliente(request, id):
    cliente = get_object_or_404(Cliente, pk=id)
    if request.method == 'POST':
        cliente.delete()
        return redirect('lista')
    return render(request, 'confirmarExclusao.html', {'cliente': cliente})