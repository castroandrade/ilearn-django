from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from django.utils.http import urlsafe_base64_decode
app_name = 'usuarios'

urlpatterns = [
    path('', views.login_view, name='login'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('activate/<uidb64>/<token>/', views.activate_account, name='activate'),
    path('perfil/', views.meu_perfil, name= 'meu_perfil'),

    path('reset_password/', 
         auth_views.PasswordResetView.as_view(template_name='registration/password_reset_form.html'), 
         name='password_reset'),
    path('reset_password_sent/', 
         auth_views.PasswordResetDoneView.as_view(template_name='registration/password_reset_done.html'), 
         name='password_reset_done'),
    path('reset/<uidb64>/<token>/', 
         auth_views.PasswordResetConfirmView.as_view(template_name='registration/password_reset_confirm.html'), 
         name='password_reset_confirm'),
    path('reset_password_complete/', 
         auth_views.PasswordResetCompleteView.as_view(template_name='registration/password_reset_complete.html'), 
         name='password_reset_complete'),
    # TODO: templates para cada view de reset_password
    #templates 
    # #path('reset_password/', views.CustomPasswordResetView.as_view(), name='password_reset'),
    #password_reset_form.html: Formulário para inserir o e-mail.
    #password_reset_done.html: Página de confirmação de envio do e-mail.
    #password_reset_confirm.html: Formulário para definir a nova senha.
    #password_reset_complete.html: Página de confirmação de que a senha foi redefinida.
]
