from django.db import models
from django.core.validators import MinValueValidator

# ==============================================================================
# 1. Modelo Clientes
# ==============================================================================
class Cliente(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Nombre Completo")
    direccion = models.CharField(max_length=255, blank=True, null=True, verbose_name="Dirección")
    email = models.EmailField(unique=True, verbose_name="Email")
    telefono = models.CharField(max_length=20, blank=True, null=True, verbose_name="Teléfono")
    fecha_registro = models.DateField(auto_now_add=True, verbose_name="Fecha de Registro")
    
    # Campo para imagen (icono)
    icono = models.ImageField(
        upload_to='iconos_clientes/', 
        blank=True, 
        null=True,
        verbose_name="Icono/Foto de Cliente"
    )

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"
        ordering = ['nombre']

# ==============================================================================
# 2. Modelo Ordenes_de_Venta
# ==============================================================================
class Orden_de_Venta(models.Model):
    # CONECTIVIDAD: Clientes_id (INT) relacionado al modelo Cliente
    cliente_fk = models.ForeignKey(
        Cliente, 
        on_delete=models.CASCADE,         # Si se borra el Cliente, se borran sus Órdenes
        related_name='ordenes',          # Permite acceder a las órdenes desde un Cliente
        verbose_name="Cliente Asociado"
    )
    
    fecha_orden = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Orden")
    
    ESTADOS = [
        ('PENDIENTE', 'Pendiente'),
        ('PAGADO', 'Pagado'),
        ('ENVIADO', 'Enviado'),
        ('ENTREGADO', 'Entregado'),
    ]
    estado_orden = models.CharField(
        max_length=20, 
        choices=ESTADOS, 
        default='PENDIENTE',
        verbose_name="Estado de la Orden"
    )
    
    monto_total = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        validators=[MinValueValidator(0.0)],
        verbose_name="Monto Total"
    )
    
    # Campo para imagen (URL_imagen)
    url_imagen = models.ImageField(
        upload_to='imagenes_ordenes/', 
        blank=True, 
        null=True,
        verbose_name="Comprobante/Imagen del Pedido"
    )

    def __str__(self):
        return f"Orden #{self.id} de {self.cliente_fk.nombre}"

    class Meta:
        verbose_name = "Orden de Venta"
        verbose_name_plural = "Órdenes de Venta"
        ordering = ['-fecha_orden']