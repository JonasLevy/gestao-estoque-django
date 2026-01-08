from django.shortcuts import render, get_object_or_404, redirect
from .models import Produto, MovimentacaoEstoque, Categoria, Fornecedor
from .forms import ProdutoForm, MovimentacaoEstoqueForm, CategoriaForm, FornecedorForm

def listar_produtos(request):
    produtos = Produto.objects.all()
    return render(request, 'estoque/listar_produtos.html', {'produtos': produtos})

def adicionar_produto(request):
    if request.method == 'POST':
        form = ProdutoForm(request.POST)
        if form.is_valid():
            produto = form.save()
            # Cria um registro de entrada inicial para o novo produto
            if produto.quantidade_em_estoque > 0:
                MovimentacaoEstoque.objects.create(
                    produto=produto,
                    quantidade=produto.quantidade_em_estoque,
                    tipo_movimentacao='entrada'
                )
            return redirect('listar_produtos')
    else:
        form = ProdutoForm()
    return render(request, 'estoque/adicionar_produto.html', {'form': form})

def editar_produto(request, pk):
    produto = get_object_or_404(Produto, pk=pk)
    if request.method == 'POST':
        form = ProdutoForm(request.POST, instance=produto)
        if form.is_valid():
            form.save()
            return redirect('listar_produtos')
    else:
        form = ProdutoForm(instance=produto)
    return render(request, 'estoque/editar_produto.html', {'form': form})

def registrar_movimentacao(request):
    if request.method == 'POST':
        form = MovimentacaoEstoqueForm(request.POST)
        if form.is_valid():
            movimentacao = form.save(commit=False)
            movimentacao.produto.atualizar_estoque(movimentacao.quantidade, movimentacao.tipo_movimentacao)
            movimentacao.save()
            return redirect('listar_produtos')
    else:
        form = MovimentacaoEstoqueForm()
    return render(request, 'estoque/registrar_movimentacao.html', {'form': form})

def historico_movimentacoes(request, pk):
    produto = get_object_or_404(Produto, pk=pk)
    movimentacoes = MovimentacaoEstoque.objects.filter(produto=produto).order_by('-data')
    return render(request, 'estoque/historico_movimentacoes.html', {'produto': produto, 'movimentacoes': movimentacoes})

def relatorio_movimentacoes(request):
    movimentacoes = MovimentacaoEstoque.objects.all().order_by('-data')
    return render(request, 'estoque/relatorio_movimentacoes.html', {'movimentacoes': movimentacoes})

# Views para Categoria
def listar_categorias(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_categorias')
    else:
        form = CategoriaForm()
    
    categorias = Categoria.objects.all()
    return render(request, 'estoque/listar_categorias.html', {'form': form, 'categorias': categorias})

def editar_categoria(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            return redirect('listar_categorias')
    else:
        form = CategoriaForm(instance=categoria)
    return render(request, 'estoque/editar_categoria.html', {'form': form})

def deletar_categoria(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    if request.method == 'POST':
        categoria.delete()
        return redirect('listar_categorias')
    return render(request, 'estoque/deletar_categoria.html', {'categoria': categoria})

# Views para Fornecedor
def listar_fornecedores(request):
    if request.method == 'POST':
        form = FornecedorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_fornecedores')
    else:
        form = FornecedorForm()
    
    fornecedores = Fornecedor.objects.all()
    return render(request, 'estoque/listar_fornecedores.html', {'form': form, 'fornecedores': fornecedores})

def editar_fornecedor(request, pk):
    fornecedor = get_object_or_404(Fornecedor, pk=pk)
    if request.method == 'POST':
        form = FornecedorForm(request.POST, instance=fornecedor)
        if form.is_valid():
            form.save()
            return redirect('listar_fornecedores')
    else:
        form = FornecedorForm(instance=fornecedor)
    return render(request, 'estoque/editar_fornecedor.html', {'form': form})

def deletar_fornecedor(request, pk):
    fornecedor = get_object_or_404(Fornecedor, pk=pk)
    if request.method == 'POST':
        fornecedor.delete()
        return redirect('listar_fornecedores')
    return render(request, 'estoque/deletar_fornecedor.html', {'fornecedor': fornecedor})