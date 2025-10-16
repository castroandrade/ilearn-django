from django.contrib import admin
from .models import Curso, ModuloCurso, Video, Resumo, Podcast, PerguntaQuiz, RespostaQuiz, Compra

# Register your models here.
admin.site.register(Curso)
admin.site.register(ModuloCurso)
admin.site.register(Video)
admin.site.register(Resumo)
admin.site.register(Podcast)
admin.site.register(Compra)
# admin.site.register(RespostaQuiz)

class RespostaInline(admin.StackedInline):
    model = RespostaQuiz
    extra = 0

class PerguntaAdmin(admin.ModelAdmin):
    fields = ['moduloCurso', 'textPerguntaQuiz']
    inlines = [RespostaInline]

admin.site.register(PerguntaQuiz, PerguntaAdmin)