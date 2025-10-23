from django.db import models

# Create your models here.

class TarefaModel(models.Model):

    status_list = {
        1: 'Pendente',
        2: 'Em Progresso',
        3: 'Concluído',
    }


    titulo = models.TextField(max_length=100)
    descricao = models.TextField(max_length=500, null=True)
    status = models.CharField(max_length=10, null=True, choices=status_list)
    data_conclusao = models.DateField(null=True)
    frequencia = models.IntegerField(null=True)


