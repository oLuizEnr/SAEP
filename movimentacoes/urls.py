from django.urls import path
from .views import criar_movimentacao, ListarMovimentacao, estoque

urlpatterns = [
    path('', estoque, name='estoque'),
    path('add/', criar_movimentacao, name='criar_movimentacao'),
    path('historico', ListarMovimentacao.as_view(), name='lista_movimentacoes'),
]