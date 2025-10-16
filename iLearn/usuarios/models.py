from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models
from cursos.models import Curso

class UsuarioManager(BaseUserManager):
    def create_user(self, mailUsuario, firstnameUsuario, lastnameUsuario, password=None, **extra_fields):
        if not mailUsuario:
            raise ValueError('O usuário deve ter um endereço de email')
        mailUsuario = self.normalize_email(mailUsuario)
        user = self.model(mailUsuario=mailUsuario, firstnameUsuario=firstnameUsuario, lastnameUsuario=lastnameUsuario, **extra_fields)
        user.set_password(password)  # Este método já lida com a senha
        user.save(using=self._db)
        return user

    def create_superuser(self, mailUsuario, firstnameUsuario, lastnameUsuario, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(mailUsuario, firstnameUsuario, lastnameUsuario, password, **extra_fields)

class Usuario(AbstractBaseUser, PermissionsMixin):
    firstnameUsuario = models.CharField(max_length=100)
    lastnameUsuario = models.CharField(max_length=100)
    cpfUsuario = models.IntegerField(unique=True, null=True)
    mailUsuario = models.EmailField(unique=True, verbose_name="Email")
    phoneUsuario = models.IntegerField(null=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)  

    objects = UsuarioManager()

    USERNAME_FIELD = 'mailUsuario'  
    REQUIRED_FIELDS = ['firstnameUsuario', 'lastnameUsuario']

    def email(self):
        return self.mailUsuario
    
    @classmethod
    def get_email_field_name(self):
        return "mailUsuario"

    def get_cursos_comprados(self):
        return Curso.objects.filter(compras__user=self, compras__status='concluida')

    def __str__(self):
        return self.mailUsuario
