from django.urls import path
from . import views

urlpatterns = [
    path("registro/", views.registro, name="registro"),
    path("", views.lista_cultivos, name="lista_cultivos"),
    path("cultivos/nuevo/", views.crear_cultivo, name="crear_cultivo"),
]