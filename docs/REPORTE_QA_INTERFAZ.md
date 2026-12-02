# RentaCar — Informe de verificación de interfaz

**Fecha:** 2 de diciembre de 2026  
**Estado:** revisión de interfaz parcial, con casos automatizados aprobados.  
**Repositorio:** [MCammisiMicaela/RentaCar](https://github.com/MCammisiMicaela/RentaCar)

## Entorno y método

Se ejecutó el código real de la aplicación con **Python 3.12, Tkinter y tkcalendar** en Ubuntu mediante una pantalla virtual (Xvfb) de 800 × 600 píxeles. El script [tests/test_interfaz.py](../tests/test_interfaz.py) abre ventanas Tkinter reales, completa campos, acciona botones y comprueba resultados de negocio con datos ficticios en un directorio temporal. Se guardan capturas PNG y se publican como artefacto de GitHub Actions.

Se inspeccionaron visualmente las nueve capturas resultantes. Esta metodología es una **prueba de interfaz automatizada acompañada de revisión visual**, no una ejecución manual en una computadora Windows.

## Casos verificados

| ID | Verificación | Resultado |
| --- | --- | --- |
| GUI-01 | Rechazo de contraseña incorrecta con mensaje visible | Aprobado |
| GUI-02 | Inicio de sesión del administrador general y acceso al menú | Aprobado |
| GUI-03 | Gestión de vehículos sin registros, mensaje y navegación de regreso | Aprobado |
| GUI-04 | Alta de administrador desde el panel y almacenamiento del hash de su contraseña | Aprobado |
| GUI-05 | Registro de cliente y comprobación de contraseña protegida | Aprobado |
| GUI-06 | Inicio de sesión de cliente, menú propio y ausencia de botón de administración | Aprobado |
| GUI-07 | Advertencia al buscar vehículos sin seleccionar ambas fechas | Aprobado |
| GUI-08 | Visualización del historial de reservas vacío y regreso al menú | Aprobado |
| GUI-09 | Apertura del buscador de vehículos sin registros y regreso al menú | Aprobado |

**Resultado:** 9 recorridos de interfaz aprobados. [Ejecución verificada de GitHub Actions](https://github.com/MCammisiMicaela/RentaCar/actions/runs/46935306455).

El flujo también ejecuta los tests de integración en [GitHub Actions](https://github.com/MCammisiMicaela/RentaCar/actions/workflows/pruebas.yml), que comprueban la lógica de contraseñas, vehículos, reservas, persistencia y roles.

## Hallazgos visuales y correcciones aplicadas

La revisión de las capturas permitió identificar y corregir:

- El botón **Volver al menú** se cortaba por el borde derecho en la gestión de autos.
- El mismo botón estaba ubicado fuera del ancho visible en **Mis reservas** y en **Buscar autos**.
- El título del calendario del menú del cliente quedaba demasiado cerca del botón **Cerrar sesión**; se acortó su texto para evitar la superposición.

Se añadieron comprobaciones geométricas en las pruebas para prevenir estas regresiones. Las capturas del último flujo muestran los controles visibles en las pantallas inspeccionadas.

## Qué falta para la revisión manual final

Permanecen **pendientes** los casos de la [guía manual de RentaCar](PRUEBAS_MANUALES.md) que requieren un recorrido completo en Windows, especialmente:

- Gestión de vehículos con datos de ejemplo y fotografías.
- Reserva de un auto real del catálogo, superposición, cancelación y calificación desde las pantallas.
- Comprobación de navegación con ratón y teclado, legibilidad en distintas escalas y comportamiento del calendario en Windows.
- Reinicio de la aplicación y confirmación de persistencia después de completar un circuito de punta a punta.
- Revisión final de datos personales, archivos locales y credenciales antiguas en el historial del repositorio.

**No se marcan como realizados esos casos manuales.** Esta evidencia confirma únicamente los recorridos automatizados y la inspección visual descritos arriba.
