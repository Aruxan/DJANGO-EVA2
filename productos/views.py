from django.shortcuts import render, get_object_or_404, redirect
from .models import Producto
from .forms import ProductoForm

def productos(request):
    datos = Producto.objects.all()
    return render(request, "productos/lista.html", {
        "lista": datos,
        "nombre_modelo": "Productos",
        "campos": ["SKU", "Nombre", "Categoría", "Proveedor", "Precio", "Stock"],
        "atributos": ["sku", "nombre", "categoria", "proveedor", "precio", "stock_actual"],
        "url_crear": "producto_crear",
        "url_editar": "producto_editar",
        "url_eliminar": "producto_eliminar",
    })

def producto_crear(request):
    form = ProductoForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("productos")
    return render(request, "productos/crear.html", {
        "form": form,
        "nombre_modelo": "Producto",
        "objeto": None
    })

def producto_editar(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    form = ProductoForm(request.POST or None, instance=producto)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("productos")
    return render(request, "productos/editar.html", {
        "form": form,
        "nombre_modelo": "Producto",
        "objeto": producto
    })

def producto_eliminar(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == "POST":
        producto.delete()
        return redirect("productos")
    return render(request, "productos/eliminar.html", {"producto": producto})
