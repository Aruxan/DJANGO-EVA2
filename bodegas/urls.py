from django.urls import path
from . import views

urlpatterns = [
    path("", views.bodegas, name="bodegas"),
    path("crear/", views.bodega_crear, name="bodega_crear"),
    path("editar/<int:pk>/", views.bodega_editar, name="bodega_editar"),
    path("eliminar/<int:pk>/", views.bodega_eliminar, name="bodega_eliminar"),
]
