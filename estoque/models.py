from django.db import models

class Fornecedor(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome

class Categoria(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome

class Produto(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    quantidade_em_estoque = models.IntegerField(default=0)
    # Relacionamento com as tabelas de categoria e fornecedor
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    fornecedor = models.ForeignKey(Fornecedor, on_delete=models.CASCADE)

    def __str__(self):
        return self.nome

    def atualizar_estoque(self, quantidade, tipo_movimentacao):
        if tipo_movimentacao == 'entrada':
            self.quantidade_em_estoque += quantidade
        elif tipo_movimentacao == 'saida':
            if self.quantidade_em_estoque >= quantidade:
                self.quantidade_em_estoque -= quantidade
            else:
                raise ValueError('Quantidade em estoque insuficiente.')
        self.save()

class MovimentacaoEstoque(models.Model):
    TIPO_MOVIMENTACAO_CHOICES = (
        ('entrada', 'Entrada'),
        ('saida', 'Saída'),
    )
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    quantidade = models.IntegerField()
    tipo_movimentacao = models.CharField(max_length=10, choices=TIPO_MOVIMENTACAO_CHOICES)
    data = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.get_tipo_movimentacao_display()} de {self.quantidade} em {self.produto}'