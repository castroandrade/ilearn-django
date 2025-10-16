from django.db import models
from django.conf import settings

class Curso(models.Model):
    nameCurso = models.CharField(max_length=100)
    descriptionCurso = models.CharField(max_length=1000)
    dateCurso = models.DateTimeField('Data de Criação')
    priceCurso = models.FloatField()
    locationCurso = models.CharField(max_length=100)

    def __str__(self):
        return self.nameCurso
    
class Compra(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='compras')
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE, related_name='compras')
    data_compra = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=[
        ('pendente', 'Pendente'),
        ('concluida', 'Concluída'),
    ], default='pendente')

    def __str__(self):
        return f"{self.user} comprou {self.curso}"


class ModuloCurso(models.Model):
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    nameModuloCurso = models.CharField(max_length=100)
    descriptionModuloCurso = models.CharField(max_length=1000)
    
    def __str__(self):
        return self.nameModuloCurso


class Video(models.Model):
    moduloCurso = models.ForeignKey(ModuloCurso, on_delete=models.CASCADE)
    nameVideo = models.CharField(max_length=100)
    descriptionVideo = models.CharField(max_length=1000)
    linkVideo = models.CharField(max_length=1000)
    
    def __str__(self):
        return self.nameVideo


class Resumo(models.Model):
    moduloCurso = models.ForeignKey(ModuloCurso, on_delete=models.CASCADE)
    nameResumo = models.CharField(max_length=100)
    textResumo = models.CharField(max_length=10000)

    def __str__(self):
        return self.nameResumo
    


class Podcast(models.Model):
    moduloCurso = models.ForeignKey(ModuloCurso, on_delete=models.CASCADE)
    namePodcast = models.CharField(max_length=100)
    descriptionPodcast = models.CharField(max_length=1000)
    linkPodcast = models.CharField(max_length=1000)

    def __str__(self):
        return self.namePodcast


class PerguntaQuiz(models.Model):
    moduloCurso = models.ForeignKey(ModuloCurso, on_delete=models.CASCADE)
    textPerguntaQuiz = models.CharField(max_length=1000)



class RespostaQuiz(models.Model):
    perguntaQuiz = models.ForeignKey(PerguntaQuiz, on_delete=models.CASCADE)
    textRespostaQuiz = models.CharField(max_length=1000)
    is_responseRespostaQuiz = models.BooleanField(default=False)
