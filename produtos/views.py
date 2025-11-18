from django.shortcuts import render
from django.views.generic import CreateView, ListView, DeleteView, UpdateView
from .models import Produto
from .forms import ProdutoForm
from django.urls import reverse_lazy

# Create your views here.
class AdicionarProduto(CreateView):
    model = Produto
    form_class = ProdutoForm
    template_name = 'produtos/add.html'
    success_url = reverse_lazy('lista_produtos')

class ListarProduto(ListView):
    model = Produto
    template_name = 'produtos/produtos.html'
    context_object_name = 'produtos'

class DeletarProduto(DeleteView):
    model = Produto
    template_name = 'produtos/delete.html'
    success_url = reverse_lazy('lista_produtos')

class AtualizarProduto(UpdateView):
    model = Produto
    form_class = ProdutoForm
    template_name = 'produtos/update.html'
    success_url = reverse_lazy('lista_produtos')