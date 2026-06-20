# Práctica Agenda de Contactos — Notas técnicas

Este documento explica las decisiones tomadas para resolver la prueba, además del README original del proyecto.

## Alcance cubierto

- **CRUD completo de Contacto**: crear, listar, editar, eliminar.
- **Dirección** (1 a 1 con Contacto): se crea automáticamente vacía al entrar por primera vez a la pantalla de edición (`get_or_create`), y se edita con un `ModelForm` independiente en su propia pestaña.
- **Teléfonos** (1 a N con Contacto): manejados con `inlineformset_factory` (Django formset), como pide el correo. Permiten agregar varias filas antes de guardar, cancelar una fila nueva sin tocar la base de datos, y eliminar una fila ya guardada.
- Pantalla de edición con 3 pestañas (Contacto / Dirección / Teléfonos), cada una con su propio formulario y botón de guardado independiente, igual que en las capturas del repo original.

## Decisiones de arquitectura

**Forms (`agenda/forms.py`)**
- `ContactoForm` y `DireccionForm`: `django.forms.ModelForm` puro, como pide el correo explícitamente.
- `TelefonoFormSet`: `inlineformset_factory(Contacto, Telefono, form=TelefonoForm, extra=0, can_delete=True)`. Se usa `extra=0` porque las filas nuevas las agrega el JavaScript del lado del cliente (no Django), y `can_delete=True` para que el formset traiga el campo oculto `DELETE` que se usa para borrar teléfonos existentes sin recargar toda la lógica de eliminación a mano.

**Vistas (`agenda/views.py`)**
- Cada pestaña de la pantalla de edición se guarda por separado: el `<form>` de cada tab manda un campo oculto `accion` (`contacto` / `direccion` / `telefonos`) y la vista decide qué formulario procesar según ese valor. Esto evita tener que mandar los tres formularios juntos en cada submit y mantiene la URL simple (`/contacto/<id>/editar/`).
- Después de guardar, se redirige (patrón POST-Redirect-GET) agregando `?tab=<nombre>` para que la página recargada abra en la misma pestaña donde el usuario estaba trabajando.

**Botón "Cancelar" vs "Eliminar" en teléfonos**
- Si la fila de teléfono **no existe en base de datos todavía** (no tiene `pk`), el botón dice "Cancelar" y solo quita la fila del DOM vía JavaScript — no se manda nada al servidor.
- Si la fila **ya existe en base de datos** (tiene `pk`), el botón dice "Eliminar", marca en automático el checkbox oculto `DELETE` del formset y oculta la fila. Al guardar, Django se encarga de borrar ese registro porque el formset lo trae marcado.
- Esto reproduce exactamente el comportamiento mostrado en las pantallas 7, 8 y 9 del README original.

**Settings**
- Se agregó `MEDIA_URL` / `MEDIA_ROOT` (no estaban configurados en el repo base) y se sirven en modo `DEBUG` desde `practica/urls.py`, necesario para que la fotografía del contacto se pueda ver después de subirla.
- Se quitó la referencia a una carpeta `upload/` en `STATICFILES_DIRS` que no existía en el repo y hubiera roto `collectstatic`/`runserver` en producción.

**requirements.txt**
- El repo original fija `Django~=2.2.7`, una versión que ya no compila con Pillow en versiones recientes de Python. El código es compatible con Django 2.2 a 4.x sin cambios (no se usó ninguna API nueva), así que se probó contra Django 3.2 LTS. Si el evaluador necesita exactamente 2.2.7, basta con tener Python 3.7/3.8 disponible.

## Cómo probar rápido

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Flujo sugerido: Inicio → Agregar contacto → llenar Nombre/Apellidos/Fotografía → Crear contacto (redirige a edición) → pestaña Dirección → llenar y Actualizar → pestaña Teléfonos → Agregar teléfono → llenar → Actualizar contacto → confirmar que el botón cambia a "Eliminar".

## Posibles mejoras si hubiera más tiempo

- Mostrar mensajes de éxito (Django messages framework) tras cada guardado.
- Vista de detalle de contacto (solo lectura) además de la de edición.
- Tests automatizados con `django.test.TestCase` para las vistas y el formset.
- Mover el JS inline del template a un archivo estático propio.
