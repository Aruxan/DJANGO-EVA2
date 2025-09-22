from django.shortcuts import render, get_object_or_404, redirect
from .models import Movimiento
from .forms import MovimientoForm

def movimientos(request):
    datos = Movimiento.objects.all()
    return render(request, "movimientos/lista.html", {
        "lista": datos,
        "nombre_modelo": "Productos",
        "campos": ["SKU", "Nombre", "Categoría", "Proveedor", "Precio", "Stock"],
        "atributos": ["sku", "nombre", "categoria", "proveedor", "precio", "stock_actual"],
        "url_crear": "producto_crear",
        "url_editar": "producto_editar",
        "url_eliminar": "producto_eliminar",
    })

def movimiento_crear(request):
    form = MovimientoForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        movimiento = form.save(commit=False)
        producto = movimiento.producto
        # Lógica de stock
        if movimiento.tipo == "ENTRADA":
            producto.stock_actual += movimiento.cantidad
        else:  # SALIDA o MERMA
            if producto.stock_actual >= movimiento.cantidad:
                producto.stock_actual -= movimiento.cantidad
            else:
                form.add_error("cantidad", "Stock insuficiente")
                return render(request, "movimientos/crear.html", {
                    "form": form,
                    "nombre_modelo": "Movimiento",
                    "objeto": None
                })
        producto.save()
        movimiento.save()
        return redirect("movimientos")
    return render(request, "movimientos/crear.html", {
        "form": form,
        "nombre_modelo": "Movimiento",
        "objeto": None
    })

def movimiento_editar(request, pk):
    movimiento = get_object_or_404(Movimiento, pk=pk)
    form = MovimientoForm(request.POST or None, instance=movimiento)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("movimientos")
    return render(request, "movimientos/editar.html", {
        "form": form,
        "nombre_modelo": "Movimiento",
        "objeto": movimiento
    })


def movimiento_eliminar(request, pk):
    movimiento = get_object_or_404(Movimiento, pk=pk)
    if request.method == "POST":
        movimiento.delete()
        return redirect("movimientos")
    return render(request, "movimientos/eliminar.html", {"movimiento": movimiento})
