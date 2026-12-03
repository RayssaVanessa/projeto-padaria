from django.db import models


class Produto(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True)
    preco = models.DecimalField(max_digits=6, decimal_places=2)
    disponivel = models.BooleanField(default=True)

    def __str__(self):
        return self.nome


class Pedido(models.Model):
    TIPOS = [('retirada', 'Retirar na padaria'), ('entrega', 'Entrega em casa')]

    cliente = models.CharField(max_length=100)
    telefone = models.CharField(max_length=20)
    produto = models.ForeignKey(Produto, on_delete=models.PROTECT)
    quantidade = models.PositiveIntegerField(default=1)
    tipo = models.CharField(max_length=10, choices=TIPOS, default='retirada')
    endereco = models.CharField(max_length=200, blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    def total(self):
        return self.produto.preco * self.quantidade

    def __str__(self):
        return f'Pedido {self.id} - {self.cliente}'
