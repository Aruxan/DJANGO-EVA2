from django.urls import path
from . import views

urlpatterns = [
    path("", views.categorias, name="categorias"),
    path("crear/", views.categoria_crear, name="categoria_crear"),
    path("editar/<int:pk>/", views.categoria_editar, name="categoria_editar"),
    path("eliminar/<int:pk>/", views.categoria_eliminar, name="categoria_eliminar"),
]
