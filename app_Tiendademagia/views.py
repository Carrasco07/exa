from django.shortcuts import render, get_object_or_404, redirect
from .models import Cliente, Orden_de_Venta
from .forms import ClienteForm, OrdenForm

# ==============================================================================
# Vistas para Clientes (CRUD)
# ==============================================================================

# 1. READ (Listar Clientes)
def listar_clientes(request):
    clientes = Cliente.objects.all().order_by('nombre')
    return render(request, 'listar_clientes.html', {'clientes': clientes})

# 2. READ (Detalle Cliente)
def detalle_cliente(request, cliente_id):
    cliente = get_object_or_404(Cliente, id=cliente_id)
    ordenes = cliente.ordenes.all() 
    return render(request, 'detalle_cliente.html', {'cliente': cliente, 'ordenes': ordenes})

# 3. CREATE (Crear Cliente)
def crear_cliente(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST, request.FILES) 
        if form.is_valid():
            form.save()
            return redirect('app_Tiendademagia:listar_clientes')
    else:
        form = ClienteForm()
    
    return render(request, 'formulario_cliente.html', {'form': form, 'titulo': 'Crear Nuevo Cliente'})

# 4. UPDATE (Editar Cliente)
def editar_cliente(request, cliente_id):
    cliente = get_object_or_404(Cliente, id=cliente_id)
    
    if request.method == 'POST':
        form = ClienteForm(request.POST, request.FILES, instance=cliente)
        if form.is_valid():
            form.save()
            return redirect('app_Tiendademagia:detalle_cliente', cliente_id=cliente.id)
    else:
        form = ClienteForm(instance=cliente)
        
    return render(request, 'formulario_cliente.html', {'form': form, 'titulo': 'Editar Cliente', 'cliente': cliente})

# 5. DELETE (Borrar Cliente)
def borrar_cliente(request, cliente_id):
    cliente = get_object_or_404(Cliente, id=cliente_id)
    
    if request.method == 'POST':
        cliente.delete()
        return redirect('app_Tiendademagia:listar_clientes')
        
    return render(request, 'confirmar_borrar.html', {'cliente': cliente, 'titulo': 'Eliminar Cliente'})


# ==============================================================================
# Vistas para Órdenes de Venta (CRUD)
# ==============================================================================

# 6. READ (Listar Órdenes)
def listar_ordenes(request):
    """Muestra una lista de todas las órdenes."""
    ordenes = Orden_de_Venta.objects.all().select_related('cliente_fk')
    return render(request, 'ordenes/listar_ordenes.html', {'ordenes': ordenes})

# 7. READ (Detalle de Orden)
def detalle_orden(request, orden_id):
    """Muestra los detalles de una orden específica."""
    orden = get_object_or_404(Orden_de_Venta.objects.select_related('cliente_fk'), id=orden_id)
    return render(request, 'ordenes/detalle_orden.html', {'orden': orden})

# 8. CREATE (Crear Orden)
def crear_orden(request):
    """Permite crear una nueva orden."""
    if request.method == 'POST':
        form = OrdenForm(request.POST, request.FILES) 
        if form.is_valid():
            form.save()
            return redirect('app_Tiendademagia:listar_ordenes')
    else:
        form = OrdenForm()
    
    return render(request, 'ordenes/formulario_orden.html', {'form': form, 'titulo': 'Crear Nueva Orden'})

# 9. UPDATE (Editar Orden)
def editar_orden(request, orden_id):
    """Permite editar una orden existente."""
    orden = get_object_or_404(Orden_de_Venta, id=orden_id)
    
    if request.method == 'POST':
        form = OrdenForm(request.POST, request.FILES, instance=orden)
        if form.is_valid():
            form.save()
            return redirect('app_Tiendademagia:detalle_orden', orden_id=orden.id)
    else:
        form = OrdenForm(instance=orden)
        
    return render(request, 'ordenes/formulario_orden.html', {'form': form, 'titulo': f'Editar Orden #{orden_id}', 'orden': orden})

# 10. DELETE (Borrar Orden)
def borrar_orden(request, orden_id):
    """Permite confirmar y borrar una orden."""
    orden = get_object_or_404(Orden_de_Venta, id=orden_id)
    
    if request.method == 'POST':
        orden.delete()
        return redirect('app_Tiendademagia:listar_ordenes')
        
    return render(request, 'ordenes/confirmar_borrar_orden.html', {'orden': orden, 'titulo': f'Eliminar Orden #{orden_id}'})