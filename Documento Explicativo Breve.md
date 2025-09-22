Documento Breve – Sistema de Inventario Django

Álvaro Contreras
Fecha: 22/09/2025

1. Diseño de modelos y relaciones

El sistema tiene cinco modelos principales:

Categoría

Campos: id, nombre (único), descripcion (opcional)

Relación: Uno a muchos con Producto

Proveedor

Campos: id, razon_social, rut, email, telefono

Relación: Uno a muchos con Producto

Bodega

Campos: id, nombre, ubicacion

Relación: Uno a muchos con Movimiento

Producto

Campos: id, sku (único), nombre, categoria (FK), proveedor (FK), precio, stock_actual

Relación: Uno a muchos con Movimiento

Movimiento

Campos: id, producto (FK), bodega (FK), tipo (ENTRADA/SALIDA/MERMA), cantidad, fecha, observacion

Diagrama de relaciones (simplificado)

Categoria 1 ────< Productos >──── 1 Proveedor
                     |
                     v
                 Movimientos
                     |
                     v
                   Bodega


Cada producto pertenece a una categoría y a un proveedor.

Cada movimiento afecta un producto en una bodega específica.

2. Lógica de movimientos y reglas de stock

Entrada: Incrementa el stock_actual del producto.

Salida: Disminuye el stock_actual del producto, sin permitir negativos.

Merma: Disminuye el stock_actual del producto, sin permitir negativos.

Validaciones implementadas:

En las vistas de creación y edición de movimientos, se verifica que la cantidad de salida o merma no exceda el stock disponible.

El stock se actualiza automáticamente después de cada movimiento.

3. Pruebas realizadas y resultados

Productos

Crear, listar, editar y eliminar productos.

Resultado: CRUD funcionando correctamente, stock se actualiza tras movimientos.

Categorías

Crear, listar, editar y eliminar categorías.

Resultado: CRUD completo, lista desplegable de categorías funcional.

Proveedores

CRUD completo.

Resultado: Se pueden seleccionar proveedores al crear o editar productos.

Bodegas

CRUD completo.

Resultado: Movimientos asignados correctamente a bodegas.

Movimientos

Crear entradas y salidas.

Resultado: Stock se actualiza correctamente, se bloquean salidas mayores al stock actual.

Capturas y evidencia: Se incluyen screenshots de la base de datos y de los CRUD funcionando, mostrando movimientos reflejados en productos.