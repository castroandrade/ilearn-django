from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario
from usuarios.forms import UsuarioRegisterForm

class CustomUsuarioAdmin(admin.ModelAdmin):
    add_form = UsuarioRegisterForm
    list_display = ('mailUsuario', 'firstnameUsuario', 'lastnameUsuario', 'is_staff', 'is_active')
    search_fields = ('mailUsuario', 'firstnameUsuario', 'lastnameUsuario')
    ordering = ('mailUsuario',)

    fieldsets = (
        (None, {'fields': ('mailUsuario', 'password')}), 
        ('Informações pessoais', {'fields': ('firstnameUsuario', 'lastnameUsuario', 'cpfUsuario', 'phoneUsuario')}),
        ('Permissões', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Datas importantes', {'fields': ('last_login',)}),
    )


admin.site.register(Usuario, CustomUsuarioAdmin)
