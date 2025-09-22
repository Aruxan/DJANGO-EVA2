from django.shortcuts import render, get_object_or_404, redirect
from .models import Bodega
from .forms import BodegaForm

def bodegas(request):
    datos = Bodega.objects.all()
    return render(request, "bodegas/lista.html", {
        "lista": datos,
        "nombre_modelo": "Productos",
        "campos": ["SKU", "Nombre", "Categoría", "Proveedor", "Precio", "Stock"],
        "atributos": ["sku", "nombre", "categoria", "proveedor", "precio", "stock_actual"],
        "url_crear": "producto_crear",
        "url_editar": "producto_editar",
        "url_eliminar": "producto_eliminar",
    })

def bodega_crear(request):
    form = BodegaForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("bodegas")
    return render(request, "bodegas/crear.html", {
        "form": form,
        "nombre_modelo": "Bodega",
        "objeto": None
    })

def bodega_editar(request, pk):
    bodega = get_object_or_404(Bodega, pk=pk)
    form = BodegaForm(request.POST or None, instance=bodega)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("bodegas")
    return render(request, "bodegas/editar.html", {
        "form": form,
        "nombre_modelo": "Bodega",
        "objeto": bodega
    })


def bodega_eliminar(request, pk):
    bodega = get_object_or_404(Bodega, pk=pk)
    if request.method == "POST":
        bodega.delete()
        return redirect("bodegas")
    return render(request, "bodegas/eliminar.html", {"bodega": bodega})
