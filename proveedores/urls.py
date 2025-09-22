from django.urls import path
from . import views

urlpatterns = [
    path("", views.proveedores, name="proveedores"),
    path("crear/", views.proveedor_crear, name="proveedor_crear"),
    path("editar/<int:pk>/", views.proveedor_editar, name="proveedor_editar"),
    path("eliminar/<int:pk>/", views.proveedor_eliminar, name="proveedor_eliminar"),
]
