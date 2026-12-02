# RentaCar — Plan de pruebas manuales

Esta guía permite comprobar el recorrido real de la aplicación de escritorio. **La existencia de este documento no significa que las pruebas se hayan ejecutado.** Registrar fecha, sistema operativo y resultado de cada caso antes de dar por cerrada la revisión.

## Preparación del entorno

1. Clonar el repositorio e instalar Python 3.12 o una versión compatible con `requirements.txt`.
2. Abrir una terminal en la carpeta del proyecto, crear un entorno virtual e instalar las dependencias:
   ~~~powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   ~~~
3. Si es la primera ejecución, establecer una contraseña segura de prueba en la variable de entorno `RENTACAR_ADMIN_PASSWORD`, siguiendo las instrucciones del [README](../README.md). **No escribir contraseñas en Git, capturas, archivos de registro ni resultados públicos.**
4. Ejecutar `python main.py`. Utilizar usuarios ficticios y vehículos de ejemplo. No subir `datos/*.json` al repositorio.
5. Antes de probar cambios en archivos existentes, hacer una copia de seguridad local de `datos/` y usar un entorno de pruebas separado.

## Casos de prueba

| ID | Caso | Procedimiento | Resultado esperado | Estado |
| --- | --- | --- | --- | --- |
| M01 | Inicio de sesión válido | Iniciar sesión con el administrador general configurado. | Se abre el menú administrativo. | Pendiente |
| M02 | Credenciales incorrectas | Ingresar una contraseña incorrecta para un usuario ficticio. | No permite ingresar y muestra un mensaje de error. | Pendiente |
| M03 | Usuario bloqueado | Bloquear una cuenta de cliente ficticia e intentar iniciar sesión. | La cuenta bloqueada no puede ingresar. | Pendiente |
| M04 | Roles de administración | Ingresar como cliente y como administrador secundario. | El cliente no accede a pantallas administrativas; el administrador secundario no gestiona administradores. | Pendiente |
| M05 | Gestión de autos | Crear, editar, bloquear, desbloquear y consultar un vehículo de prueba. | Los cambios se reflejan y se conservan al reiniciar. | Pendiente |
| M06 | Fechas y disponibilidad | Registrar un período de indisponibilidad y buscar el vehículo en esas fechas. | No se ofrece el vehículo como disponible. | Pendiente |
| M07 | Reserva válida | Iniciar sesión como cliente y crear una reserva con fechas futuras. | Se genera la reserva y aparece en Mis reservas. | Pendiente |
| M08 | Superposición de reservas | Intentar reservar el mismo vehículo con fechas superpuestas. | La segunda reserva se rechaza. | Pendiente |
| M09 | Cancelación y calificación | Cancelar una reserva propia y calificar una reserva finalizada. | Se actualizan los estados; no se permiten calificaciones repetidas ni fuera de rango. | Pendiente |
| M10 | Persistencia | Cerrar y volver a abrir la aplicación. | Los usuarios, vehículos y reservas de prueba mantienen sus datos. | Pendiente |
| M11 | Accesibilidad y presentación | Recorrer pantallas con teclado y comprobar etiquetas, mensajes, imágenes y dimensiones en Windows. | No hay elementos ilegibles ni flujos principales bloqueados. | Pendiente |
| M12 | Administración de usuarios | Desde administrador general, crear y eliminar un administrador ficticio; volver al menú. | Se guardan los cambios y no se permite eliminar al administrador general. | Pendiente |

## Verificaciones adicionales

- [ ] Confirmar que la aplicación inicia en una instalación nueva sin archivos JSON preexistentes.
- [ ] Revisar errores al ingresar datos inválidos, vacíos o fechas imposibles.
- [ ] Probar el funcionamiento después de cerrar sesión e ingresar con otra cuenta.
- [ ] Verificar que no haya datos personales reales, contraseñas ni archivos temporales entre los cambios pendientes de Git.
- [ ] Revisar los mensajes de error, el tamaño de las ventanas y el comportamiento de los controles en un equipo Windows.
- [ ] Registrar cualquier fallo con pasos para reproducirlo; corregir y repetir el caso.

## Registro de ejecución

- **Fecha:** pendiente.
- **Sistema operativo y versión de Python:** pendiente.
- **Responsable de la verificación:** pendiente.
- **Casos aprobados / fallidos:** pendiente.
- **Problemas encontrados y correcciones:** pendiente.

## Automatización existente

Las pruebas que sí se ejecutan automáticamente están en [GitHub Actions](https://github.com/MCammisiMicaela/RentaCar/actions/workflows/pruebas.yml). Son pruebas de integración y controles de permisos **sin interacción visual completa con Tkinter**. La revisión visual/manual es una tarea distinta y permanece abierta.
