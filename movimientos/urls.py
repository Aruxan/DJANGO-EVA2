from django.urls import path
from . import views

urlpatterns = [
    path("", views.movimientos, name="movimientos"),
    path("crear/", views.movimiento_crear, name="movimiento_crear"),
    path("editar/<int:pk>/", views.movimiento_editar, name="movimiento_editar"),
    path("eliminar/<int:pk>/", views.movimiento_eliminar, name="movimiento_eliminar"),
]
