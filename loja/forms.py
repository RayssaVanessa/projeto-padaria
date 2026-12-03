from django import forms

from .models import Pedido, Produto


class PedidoForm(forms.ModelForm):
    produto = forms.ModelChoiceField(queryset=Produto.objects.filter(disponivel=True))

    class Meta:
        model = Pedido
        fields = ['cliente', 'telefone', 'produto', 'quantidade', 'tipo', 'endereco']
        labels = {
            'cliente': 'Seu nome',
            'tipo': 'Como deseja receber',
            'endereco': 'Endereço (somente para entrega)',
        }

    def clean(self):
        dados = super().clean()
        if dados.get('tipo') == 'entrega' and not dados.get('endereco'):
            self.add_error('endereco', 'Informe o endereço para entrega.')
        return dados
