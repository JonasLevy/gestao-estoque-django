from django.urls import path
from . import views

urlpatterns = [
    path('', views.listar_produtos, name='listar_produtos'),
    path('adicionar/', views.adicionar_produto, name='adicionar_produto'),
    path('editar/<int:pk>/', views.editar_produto, name='editar_produto'),
    path('movimentacao/', views.registrar_movimentacao, name='registrar_movimentacao'),
    path('historico/<int:pk>/', views.historico_movimentacoes, name='historico_movimentacoes'),
    path('relatorio/', views.relatorio_movimentacoes, name='relatorio_movimentacoes'),

    # URLs para Categoria
    path('categorias/', views.listar_categorias, name='listar_categorias'),
    path('categorias/editar/<int:pk>/', views.editar_categoria, name='editar_categoria'),
    path('categorias/deletar/<int:pk>/', views.deletar_categoria, name='deletar_categoria'),

    # URLs para Fornecedor
    path('fornecedores/', views.listar_fornecedores, name='listar_fornecedores'),
    path('fornecedores/editar/<int:pk>/', views.editar_fornecedor, name='editar_fornecedor'),
    path('fornecedores/deletar/<int:pk>/', views.deletar_fornecedor, name='deletar_fornecedor'),
]
