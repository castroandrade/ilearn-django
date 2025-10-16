from django.http import Http404
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_str, force_bytes
from django.shortcuts import render, redirect
from django.contrib.auth import logout, login, authenticate, get_user_model
from django.contrib.auth.tokens import default_token_generator
from django.core.mail import send_mail
from django.urls import reverse
from django.conf import settings
from django.contrib import messages 
from .forms import UsuarioRegisterForm, UsuarioLoginForm
from .models import Usuario
from django.contrib.auth.views import PasswordResetView
from cursos.models import Curso, Compra
from django.core.paginator import Paginator

class CustomPasswordResetView(PasswordResetView):
    def get_users(self, email):
        """
        Sobrescreve o método para usar o campo 'mailUsuario' no lugar de 'email'
        """
        UserModel = get_user_model()  # Obtém o modelo de usuário personalizado
        return UserModel.objects.filter(mailUsuario=email)  # Utiliza 'mailUsuario' em vez de 'email'


def logout_view(request):
    logout(request)
    messages.success(request, "Você saiu da sua conta com sucesso.")
    return redirect('usuarios:login')


def send_activation_email(user):
    uid = urlsafe_base64_encode(force_bytes(user.pk))
    token = default_token_generator.make_token(user)
    activation_link = reverse('usuarios:activate', kwargs={'uidb64': uid, 'token': token})
    full_link = f"http://127.0.0.1:8000{activation_link}"

    send_mail(
        'Ativação de Conta',
        f'Clique no link para ativar sua conta: {full_link}',
        settings.EMAIL_HOST_USER,
        [user.mailUsuario],
        fail_silently=False,
    )


def register(request):
    if request.method == 'POST':
        form = UsuarioRegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_active = False
            user.save()
            send_activation_email(user)
            messages.success(request, 'Link de ativação de conta enviado para o seu email cadastrado.')
            return redirect('usuarios:login') 
    else:
        form = UsuarioRegisterForm()
    return render(request, 'usuarios/register.html', {'form': form})


User = get_user_model()

def activate_account(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))  # Decodifica o uid
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    if user is not None and default_token_generator.check_token(user, token):
        user.is_active = True
        user.save()
        messages.success(request, "Conta ativada com sucesso! Você pode fazer login.")
        return redirect('usuarios:login')  # Redireciona para a página de login
    else:
        messages.error(request, "Link de ativação inválido ou expirado.")
        return render(request, 'usuarios/activation_invalid.html')


def login_view(request):
    if request.method == 'POST':
        form = UsuarioLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']

            try:
                user = User.objects.get(mailUsuario=email)
            except User.DoesNotExist:
                messages.error(request, 'Email não encontrado.')
                return render(request, 'usuarios/login.html', {'form': form})
            
            user = authenticate(request, username=email, password=password)  # Usa o email como username

            if user is not None:
                login(request, user)
                messages.success(request, f"Bem-vindo, {user.firstnameUsuario}! Você está logado com sucesso.")
                return redirect('cursos:listarCurso')  # Redireciona após o login bem-sucedido
            else:
                messages.error(request, "Email ou senha incorretos.")
                return render(request, 'usuarios/login.html', {'form': form})

    else:
        form = UsuarioLoginForm()
    return render(request, 'usuarios/login.html', {'form': form})


def meu_perfil(request):
    cursos_comprados = Compra.objects.filter(user=request.user).values_list('curso_id', flat=True)
    
    cursos = Curso.objects.filter(id__in=cursos_comprados).order_by('-dateCurso')

    paginator = Paginator(cursos, 20)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'usuarios/meu_perfil.html', {
        'cursos': page_obj,
        'cursos_comprados': cursos_comprados
    })
