from django.shortcuts import render
from django.views.generic import CreateView, ListView
from .models import Movimentacao
from .forms import MovimentacaoForm
from django.urls import reverse_lazy
from produtos.models import Produto

# Create your views here.
def criar_movimentacao(request):
    if request.method == "POST":
        form = MovimentacaoForm(request.POST)
        if form.is_valid():
            mov = form.save(commit=False)
            mov.autor = request.user  # <-- AQUI
            mov.save()
            return redirect('lista_movimentacoes')
    else:
        form = MovimentacaoForm()

    return render(request, "movimentacoes/add.html", {"form": form})

class ListarMovimentacao(ListView):
    model = Movimentacao
    template_name = 'movimentacoes/movimentacoes.html'
    context_object_name = 'movimentacoes'

def estoque(request):
    produtos = Produto.objects.all().order_by('nome')
    return render(request, 'movimentacoes/estoque.html', {'estoque': produtos})