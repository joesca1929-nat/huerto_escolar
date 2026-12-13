from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CultivoForm
from .models import Cultivo


def registro(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("lista_cultivos")
    else:
        form = UserCreationForm()
    return render(request, "huerto/registro.html", {"form": form})


@login_required
def lista_cultivos(request):
    cultivos = Cultivo.objects.filter(usuario=request.user)
    return render(request, "huerto/lista_cultivos.html", {"cultivos": cultivos})


@login_required
def crear_cultivo(request):
    if request.method == "POST":
        form = CultivoForm(request.POST)
        if form.is_valid():
            cultivo = form.save(commit=False)
            cultivo.usuario = request.user
            cultivo.save()
            return redirect("lista_cultivos")
    else:
        form = CultivoForm()
    return render(request, "huerto/crear_cultivo.html", {"form": form})


@login_required
def detalle_cultivo(request, pk):
    cultivo = get_object_or_404(Cultivo, pk=pk, usuario=request.user)
    return render(request, "huerto/detalle_cultivo.html", {"cultivo": cultivo})