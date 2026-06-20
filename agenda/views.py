from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse

from .models import Contacto, Direccion
from .forms import ContactoForm, DireccionForm, TelefonoFormSet


def inicio(request):
    contactos = Contacto.objects.all().order_by("nombre", "apellidos")
    context = {
        "titulo": "Contactos",
        "contactos": contactos,
    }
    return render(request, "agenda/inicio.html", context)


def contacto_nuevo(request):
    if request.method == "POST":
        form = ContactoForm(request.POST, request.FILES)
        if form.is_valid():
            contacto = form.save()
            return redirect(reverse("agenda:contacto_editar", args=[contacto.pk]))
    else:
        form = ContactoForm()

    context = {
        "titulo": "Nuevo",
        "form": form,
    }
    return render(request, "agenda/contacto_nuevo.html", context)


def contacto_editar(request, pk):
    contacto = get_object_or_404(Contacto, pk=pk)
    direccion, _ = Direccion.objects.get_or_create(
        contacto=contacto,
        defaults={
            "calle": "",
            "numero_exterior": "",
            "numero_interior": "",
            "colonia": "",
            "municipio": "",
            "estado": "",
            "referencias": "",
        },
    )

    tab = request.POST.get("tab", request.GET.get("tab", "contacto"))

    contacto_form = ContactoForm(instance=contacto)
    direccion_form = DireccionForm(instance=direccion)
    telefono_formset = TelefonoFormSet(instance=contacto, prefix="telefonos")

    if request.method == "POST":
        accion = request.POST.get("accion")

        if accion == "contacto":
            contacto_form = ContactoForm(request.POST, request.FILES, instance=contacto)
            if contacto_form.is_valid():
                contacto_form.save()
                return redirect(reverse("agenda:contacto_editar", args=[contacto.pk]))
            tab = "contacto"

        elif accion == "direccion":
            direccion_form = DireccionForm(request.POST, instance=direccion)
            if direccion_form.is_valid():
                direccion_form.save()
                return redirect(f"{reverse('agenda:contacto_editar', args=[contacto.pk])}?tab=direccion")
            tab = "direccion"

        elif accion == "telefonos":
            telefono_formset = TelefonoFormSet(request.POST, instance=contacto, prefix="telefonos")
            if telefono_formset.is_valid():
                telefono_formset.save()
                return redirect(f"{reverse('agenda:contacto_editar', args=[contacto.pk])}?tab=telefonos")
            tab = "telefonos"

    context = {
        "titulo": "Editar",
        "contacto": contacto,
        "contacto_form": contacto_form,
        "direccion_form": direccion_form,
        "telefono_formset": telefono_formset,
        "tab": tab,
    }
    return render(request, "agenda/contacto_editar.html", context)


def contacto_eliminar(request, pk):
    contacto = get_object_or_404(Contacto, pk=pk)
    if request.method == "POST":
        contacto.delete()
        return redirect(reverse("agenda:inicio"))
    return redirect(reverse("agenda:inicio"))
