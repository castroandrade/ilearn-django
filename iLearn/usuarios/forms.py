from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Usuario


class UsuarioRegisterForm(UserCreationForm):
    class Meta:
        model = Usuario
        fields = ['firstnameUsuario', 'lastnameUsuario', 'cpfUsuario', 'mailUsuario', 'phoneUsuario']
        labels = {
            'firstnameUsuario': 'Primeiro Nome',
            'lastnameUsuario': 'Último Nome',
            'cpfUsuario': 'CPF',
            'mailUsuario': 'Email',
            'phoneUsuario': 'Número de Celular',
        }


class UsuarioLoginForm(forms.Form):
    email = forms.EmailField(label='Email')
    password = forms.CharField(widget=forms.PasswordInput, label='Senha')
