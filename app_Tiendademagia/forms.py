from django import forms
from .models import Cliente, Orden_de_Venta

class ClienteForm(forms.ModelForm):
    """Formulario para crear y editar clientes."""
    class Meta:
        model = Cliente
        fields = ['nombre', 'direccion', 'email', 'telefono', 'icono']

class OrdenForm(forms.ModelForm):
    """Formulario para crear y editar órdenes de venta."""
    class Meta:
        model = Orden_de_Venta
        # cliente_fk (Foreign Key) debe ser incluido para seleccionar el cliente
        fields = ['cliente_fk', 'estado_orden', 'monto_total', 'url_imagen'] 
        widgets = {
            'cliente_fk': forms.Select(attrs={'class': 'form-control'}),
            'estado_orden': forms.Select(attrs={'class': 'form-control'}),
            'monto_total': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
        }