from django.http import HttpResponse, Http404, JsonResponse
from .models import Curso, ModuloCurso, Compra
from django.contrib import messages
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required 
from django.core.paginator import Paginator
from .apimercadopago import gerar_link_pagamento


def listarCurso(request):
    cursos = Curso.objects.all().order_by('-dateCurso')
    busca = request.GET.get("search")
    if busca:
        cursos = Curso.objects.filter(nameCurso__icontains=busca)

    # Obter os cursos comprados pelo usuário (apenas para usuários logados)
    cursos_comprados = []
    if request.user.is_authenticated:
        cursos_comprados = Compra.objects.filter(user=request.user).values_list('curso_id', flat=True)
    
    paginator = Paginator(cursos, 20)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    
    return render(request, "cursos/index.html", {
        "cursos_list": page_obj,
        "cursos_comprados": cursos_comprados
    })

def listarModuloCurso(request, id_curso):
    try:
        curso = Curso.objects.get(pk=id_curso)
    except Curso.DoesNotExist:
        raise Http404("Este curso não existe")
    return render(request, "cursos/modulocurso.html", {'curso': curso})


def listarInsideModuloCurso(request, id_curso, id_modulocurso):
    try:
        curso = Curso.objects.get(pk=id_curso)
        modulo = ModuloCurso.objects.get(pk=id_modulocurso)
    except Curso.DoesNotExist:
        raise Http404("Este curso não existe")
    except ModuloCurso.DoesNotExist:
        raise Http404("Este módulo não existe")
    return render(request, "cursos/insidecurso.html", {'curso': curso, 'modulo': modulo})

def adicionar_ao_carrinho(request, curso_id):
    curso = get_object_or_404(Curso, id=curso_id)
    carrinho = request.session.get('carrinho', {})

    if str(curso_id) in carrinho:
        messages.warning(request, f"{curso.nameCurso} já está no carrinho.")
    else:
        carrinho[str(curso_id)] = {
            'nome': curso.nameCurso,
            'preco': curso.priceCurso,
            'quantidade': 1,
        }
        request.session['carrinho'] = carrinho
        messages.success(request, f"{curso.nameCurso} foi adicionado ao carrinho.")
    
    return redirect('cursos:listar_carrinho')


def remover_do_carrinho(request, curso_id):
    carrinho = request.session.get('carrinho', {})


    if str(curso_id) in carrinho:
        del carrinho[str(curso_id)]
        request.session['carrinho'] = carrinho
        messages.success(request, "Curso removido do carrinho.")
    else:
        messages.error(request, "Curso não encontrado no carrinho.")
    
    return redirect('cursos:listar_carrinho')


def listar_carrinho(request):
    carrinho = request.session.get('carrinho', {})
    total = sum(item['preco'] for item in carrinho.values())  # Cada curso tem quantidade fixa de 1

    return render(request, 'cursos/listar_carrinho.html', {'carrinho': carrinho, 'total': total})

def comprar_carrinho(request):
    carrinho = request.session.get('carrinho', {})
    if not carrinho:
        messages.error(request, "Seu carrinho está vazio.")
        return redirect('cursos:listar_carrinho')

    if not request.user.is_authenticated:
        messages.error(request, "Você precisa estar logado para finalizar a compra.")
        return redirect('usuarios:login')
    
    link_pagamento = gerar_link_pagamento(carrinho)
    return redirect(link_pagamento)
    


def compra_autorizada(request):
    
    # Registrar a compra
    for curso_id, item in carrinho.items():
        curso = get_object_or_404(Curso, id=curso_id)
        Compra.objects.create(user=request.user, curso=curso, status='concluida')

    # Esvaziar o carrinho
    request.session['carrinho'] = {}
    messages.success(request, "Compra realizada com sucesso! Os cursos agora estão disponíveis no seu perfil.")
    return redirect('usuarios:meu_perfil')


def compra_negada(request):
    # Você pode acessar os parâmetros da URL se necessário
    collection_status = request.GET.get('collection_status')
    payment_status = request.GET.get('status')
    payment_id = request.GET.get('payment_id')

    # Exibir uma mensagem de erro ou redirecionar o usuário para outra página
    if collection_status == 'rejected' or payment_status == 'rejected':
        messages.error(request, "Pagamento não concluído. Tente novamente.")
    
    return redirect('cursos:listar_carrinho')


def gerar_preference(request):
    if request.method == "POST":
        carrinho = request.session.get('carrinho', {})
        if not carrinho:
            return JsonResponse({"error": "Carrinho vazio"}, status=400)

        preference_id = gerar_link_pagamento(carrinho)
        return JsonResponse({"preference_id": preference_id})
    return JsonResponse({"error": "Método não permitido"}, status=405)
