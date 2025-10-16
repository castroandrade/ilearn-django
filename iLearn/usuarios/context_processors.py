from .models import Usuario

def user_info(request):
    usuario_id = request.session.get('usuario_id')
    usuario = None

    if usuario_id:
        try:
            usuario = Usuario.objects.get(id=usuario_id)
        except Usuario.DoesNotExist:
            usuario = None

    return {'usuario': usuario}
