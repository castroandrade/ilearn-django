from django.urls import path
from . import views

app_name = 'cursos'

urlpatterns = [
    path('', views.listarCurso, name='listarCurso'),
    path('<int:id_curso>/', views.listarModuloCurso, name='listarModuloCurso'),
    path('<int:id_curso>/<int:id_modulocurso>/', views.listarInsideModuloCurso, name='listarInsideModuloCurso'),
    path('carrinho/', views.listar_carrinho, name='listar_carrinho'),
    path('carrinho/adicionar/<int:curso_id>/', views.adicionar_ao_carrinho, name='adicionar_ao_carrinho'),
    path('carrinho/remover/<int:curso_id>/', views.remover_do_carrinho, name='remover_do_carrinho'),
    path('carrinho/comprar/', views.comprar_carrinho, name='comprar_carrinho'),
    path('compranegada/', views.compra_negada, name='compra_negada'),
    path('compraautorizada/', views.compra_autorizada, name='compra_autorizada'),
]
