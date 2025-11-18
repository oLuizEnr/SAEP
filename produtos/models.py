from django.db import models
from django.db.models import Sum, Case, When, IntegerField, F

# Create your models here.
class Produto(models.Model):
    nome = models.TextField(max_length=25, null=False)
    peso = models.FloatField(null=False)
    tamanho = models.FloatField(null=False)
    material = models.TextField(null=False)
    estoque_minimo = models.IntegerField(null=False)

    @property
    def qtde_atual(self):
        resultado = self.movimentacao_set.aggregate(
            qtde_atual=Sum(
                Case(
                    When(tipo='Entrada', then='quantidade'),
                    When(tipo='Saida', then=-1 * F('quantidade')),
                    output_field = IntegerField()
                )
            )
        )
        return resultado['qtde_atual'] or 0

    def __str__(self):
        return self.nome
    