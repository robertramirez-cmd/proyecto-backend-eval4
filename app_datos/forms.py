from django import forms
from .models import TourExpedicion

class TourExpedicionForm(forms.ModelForm):
    class Meta:
        model = TourExpedicion
        fields = [
            'codigo', 'titulo', 'region', 'descripcion', 
            'tarifa_persona', 'cupos_disponibles', 'estado', 
            'imagen', 'activo'
        ]
        widgets = {
            'codigo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: NOR-03'}),
            'titulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Título de la expedición'}),
            'region': forms.Select(attrs={'class': 'form-select'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Detalles de la ruta...'}),
            'tarifa_persona': forms.NumberInput(attrs={'class': 'form-control'}),
            'cupos_disponibles': forms.NumberInput(attrs={'class': 'form-control'}),
            'estado': forms.Select(attrs={'class': 'form-select'}),
            'imagen': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'activo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def clean_tarifa_persona(self):
        tarifa = self.cleaned_data.get('tarifa_persona')
        if tarifa is not None and tarifa < 0:
            raise forms.ValidationError("La tarifa por persona no puede ser un valor negativo.")
        return tarifa

    def clean_cupos_disponibles(self):
        cupos = self.cleaned_data.get('cupos_disponibles')
        if cupos is not None and cupos < 0:
            raise forms.ValidationError("Los cupos disponibles no pueden ser negativos.")
        return cupos