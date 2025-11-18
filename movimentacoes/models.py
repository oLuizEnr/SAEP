from django.db import models
from produtos.models import Produto
from django.contrib.auth.models import User

# Create your models here.
class Movimentacao(models.Model):
    TIPO_CHOICES = [
        ('Entrada', 'Entrada'),
        ('Saida', 'Saida')
    ]

    tipo = models.CharField(choices=TIPO_CHOICES, null=False)
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE, null=False)
    quantidade = models.IntegerField(null=False)
    data = models.DateTimeField(auto_now_add=True)

    autor = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="movimentacoes",
        blank=True,
        null=True,
    )

    def __str__(self):
        return f'Movimentação do produto: {self.produto}, tipo: {self.tipo}, quantidade: {self.quantidade}, data: {self.data}. Feita pelo usuário:'