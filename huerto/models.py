from django.contrib.auth.models import User
from django.db import models


class Cultivo(models.Model):
    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="cultivos",
    )
    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=100, blank=True)
    fecha_siembra = models.DateField(null=True, blank=True)
    notas = models.TextField(blank=True)

    def __str__(self):
        return f"{self.nombre} ({self.usuario.username})"