from django import forms
from django.forms import inlineformset_factory

from .models import Contacto, Direccion, Telefono


class ContactoForm(forms.ModelForm):
    fecha_nacio = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={"type": "date", "class": "form-control"}),
        label="Fecha nacio",
    )

    class Meta:
        model = Contacto
        fields = ["nombre", "apellidos", "fotografia", "fecha_nacio"]
        widgets = {
            "nombre": forms.TextInput(attrs={"class": "form-control"}),
            "apellidos": forms.TextInput(attrs={"class": "form-control"}),
            "fotografia": forms.ClearableFileInput(attrs={"class": "form-control"}),
        }


class DireccionForm(forms.ModelForm):
    class Meta:
        model = Direccion
        fields = [
            "calle",
            "numero_exterior",
            "numero_interior",
            "colonia",
            "municipio",
            "estado",
            "referencias",
        ]
        widgets = {
            "calle": forms.TextInput(attrs={"class": "form-control"}),
            "numero_exterior": forms.TextInput(attrs={"class": "form-control"}),
            "numero_interior": forms.TextInput(attrs={"class": "form-control"}),
            "colonia": forms.TextInput(attrs={"class": "form-control"}),
            "municipio": forms.TextInput(attrs={"class": "form-control"}),
            "estado": forms.Select(attrs={"class": "form-select"}),
            "referencias": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
        }


class TelefonoForm(forms.ModelForm):
    class Meta:
        model = Telefono
        fields = ["tipo", "alias", "numero"]
        widgets = {
            "tipo": forms.Select(attrs={"class": "form-select"}),
            "alias": forms.TextInput(attrs={"class": "form-control"}),
            "numero": forms.TextInput(attrs={"class": "form-control"}),
        }


TelefonoFormSet = inlineformset_factory(
    Contacto,
    Telefono,
    form=TelefonoForm,
    extra=0,
    can_delete=True,
)
