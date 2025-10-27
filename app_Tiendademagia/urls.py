from django.urls import path
from . import views

# Define el namespace de la aplicación
app_name = 'app_Tiendademagia'

urlpatterns = [
    # --- Rutas de Clientes (CRUD) ---
    path('', views.listar_clientes, name='listar_clientes'), 
    path('cliente/<int:cliente_id>/', views.detalle_cliente, name='detalle_cliente'),
    path('cliente/crear/', views.crear_cliente, name='crear_cliente'),
    path('cliente/editar/<int:cliente_id>/', views.editar_cliente, name='editar_cliente'),
    path('cliente/borrar/<int:cliente_id>/', views.borrar_cliente, name='borrar_cliente'),
    
    # --- Rutas de Órdenes de Venta (CRUD) ---
    path('ordenes/', views.listar_ordenes, name='listar_ordenes'),
    path('orden/<int:orden_id>/', views.detalle_orden, name='detalle_orden'),
    path('orden/crear/', views.crear_orden, name='crear_orden'),
    path('orden/editar/<int:orden_id>/', views.editar_orden, name='editar_orden'),
    path('orden/borrar/<int:orden_id>/', views.borrar_orden, name='borrar_orden'),
]