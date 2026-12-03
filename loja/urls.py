from django.urls import path

from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('cardapio/', views.cardapio, name='cardapio'),
    path('pedido/', views.fazer_pedido, name='fazer_pedido'),
    path('pedido/<int:id>/', views.pedido_confirmado, name='pedido_confirmado'),
    path('contato/', views.contato, name='contato'),
]
