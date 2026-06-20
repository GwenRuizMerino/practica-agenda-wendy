from django.urls import path
from . import views

app_name = "agenda"

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("contacto/nuevo/", views.contacto_nuevo, name="contacto_nuevo"),
    path("contacto/<int:pk>/editar/", views.contacto_editar, name="contacto_editar"),
    path("contacto/<int:pk>/eliminar/", views.contacto_eliminar, name="contacto_eliminar"),
]
