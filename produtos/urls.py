from django.urls import path
from .views import AdicionarProduto, ListarProduto, DeletarProduto, AtualizarProduto

urlpatterns = [
    path('', ListarProduto.as_view(), name='lista_produtos'),
    path('add/', AdicionarProduto.as_view(), name='add_produto'),
    path('delete/<int:pk>', DeletarProduto.as_view()),
    path('update/<int:pk>', AtualizarProduto.as_view()),
]