from django import forms
from .models import Cultivo


class CultivoForm(forms.ModelForm):
    class Meta:
        model = Cultivo
        fields = ["nombre", "tipo", "fecha_siembra", "notas"]
        widgets = {
            "nombre": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ej. Tomate riñón, Lechuga, Cilantro",
            }),
            "tipo": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ej. Hortaliza, Aromática, Frutal",
            }),
            "fecha_siembra": forms.DateInput(attrs={
                "type": "date",
                "class": "form-control",
            }),
            "notas": forms.Textarea(attrs={
                "rows": 3,
                "class": "form-control",
                "placeholder": "Riego, abono, ubicación o cuidados...",
            }),
        }