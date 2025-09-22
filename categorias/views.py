from django.shortcuts import render, get_object_or_404, redirect
from .models import Categoria
from .forms import CategoriaForm

def categorias(request):
    datos = Categoria.objects.all()
    return render(request, "categorias/lista.html", {
        "lista": datos,
        "nombre_modelo": "Productos",
        "campos": ["SKU", "Nombre", "Categoría", "Proveedor", "Precio", "Stock"],
        "atributos": ["sku", "nombre", "categoria", "proveedor", "precio", "stock_actual"],
        "url_crear": "producto_crear",
        "url_editar": "producto_editar",
        "url_eliminar": "producto_eliminar",
    })

def categoria_crear(request):
    form = CategoriaForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("categorias")
    return render(request, "categorias/crear.html", {
        "form": form,
        "nombre_modelo": "Categoría",
        "objeto": None
    })

def categoria_editar(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    form = CategoriaForm(request.POST or None, instance=categoria)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("categorias")
    return render(request, "categorias/editar.html", {
        "form": form,
        "nombre_modelo": "Categoría",
        "objeto": categoria
    })


def categoria_eliminar(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    if request.method == "POST":
        categoria.delete()
        return redirect("categorias")
    return render(request, "categorias/eliminar.html", {"categoria": categoria})
