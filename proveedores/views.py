from django.shortcuts import render, get_object_or_404, redirect
from .models import Proveedor
from .forms import ProveedorForm

def proveedores(request):
    datos = Proveedor.objects.all()
    return render(request, "proveedores/lista.html", {
        "lista": datos,
        "nombre_modelo": "Productos",
        "campos": ["SKU", "Nombre", "Categoría", "Proveedor", "Precio", "Stock"],
        "atributos": ["sku", "nombre", "categoria", "proveedor", "precio", "stock_actual"],
        "url_crear": "producto_crear",
        "url_editar": "producto_editar",
        "url_eliminar": "producto_eliminar",
    })

def proveedor_crear(request):
    form = ProveedorForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("proveedores")
    return render(request, "proveedores/crear.html", {
        "form": form,
        "nombre_modelo": "Proveedor",
        "objeto": None
    })

def proveedor_editar(request, pk):
    proveedor = get_object_or_404(Proveedor, pk=pk)
    form = ProveedorForm(request.POST or None, instance=proveedor)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("proveedores")
    return render(request, "proveedores/editar.html", {
        "form": form,
        "nombre_modelo": "Proveedor",
        "objeto": proveedor
    })


def proveedor_eliminar(request, pk):
    proveedor = get_object_or_404(Proveedor, pk=pk)
    if request.method == "POST":
        proveedor.delete()
        return redirect("proveedores")
    return render(request, "proveedores/eliminar.html", {"proveedor": proveedor})
