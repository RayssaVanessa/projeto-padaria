from django.shortcuts import get_object_or_404, redirect, render

from .forms import PedidoForm
from .models import Pedido, Produto


def inicio(request):
    destaques = Produto.objects.filter(disponivel=True)[:3]
    return render(request, 'loja/inicio.html', {'destaques': destaques})


def cardapio(request):
    produtos = Produto.objects.filter(disponivel=True)
    return render(request, 'loja/cardapio.html', {'produtos': produtos})


def fazer_pedido(request):
    form = PedidoForm(request.POST or None, initial={'produto': request.GET.get('produto')})
    if form.is_valid():
        pedido = form.save()
        return redirect('pedido_confirmado', pedido.id)
    return render(request, 'loja/pedido.html', {'form': form})


def pedido_confirmado(request, id):
    pedido = get_object_or_404(Pedido, id=id)
    return render(request, 'loja/confirmado.html', {'pedido': pedido})


def contato(request):
    return render(request, 'loja/contato.html')
