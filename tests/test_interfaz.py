"""Recorrido de interfaz Tkinter sobre una pantalla virtual de Linux.

Prueba los widgets reales de login, alta de cuentas y navegación.
NO sustituye la revisión manual completa de la app en Windows.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import sys
import tempfile
import tkinter as tk
from datetime import date, timedelta
import time

from tkcalendar import DateEntry
from PIL import ImageGrab

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE))

from config.precarga_admin import crear_admin_general
from interfaces.comunes.login import mostrar_login
from servicios.seguridad import verificar_contrasena

ADMIN_PASSWORD = "ClaveTemporalSoloParaPruebas2026"
CLIENT_PASSWORD = "ClaveCliente2026"
SECOND_ADMIN_PASSWORD = "ClaveAdminSecundario2026"


def widgets(raiz):
    for hijo in raiz.winfo_children():
        yield hijo
        yield from widgets(hijo)


def boton(raiz, texto):
    candidatos = [
        w for w in widgets(raiz)
        if isinstance(w, tk.Button) and w.cget("text") == texto
    ]
    assert len(candidatos) == 1, f"Botón '{texto}': {len(candidatos)} coincidencias"
    return candidatos[0]


def entradas(raiz):
    return [w for w in widgets(raiz) if isinstance(w, tk.Entry) and not isinstance(w, DateEntry)]


def etiquetado(raiz, fragmento):
    return any(
        fragmento.casefold() in str(w.cget("text")).casefold()
        for w in widgets(raiz)
        if isinstance(w, tk.Label)
    )


def actualizar(raiz):
    raiz.update_idletasks()
    raiz.update()


def preparar_formulario(raiz, usuario, password):
    campos = entradas(raiz)
    assert len(campos) == 6, f"Esperábamos seis campos de registro; hay {len(campos)}"
    valores = {
        0: "Persona",
        1: "Prueba",
        2: "3421234567",
        3: usuario,
        4: password,
        5: password
    }
    for i, valor in valores.items():
        campos[i].delete(0, tk.END)
        campos[i].insert(0, valor)
    fechas = [w for w in widgets(raiz) if isinstance(w, DateEntry)]
    assert len(fechas) == 1
    fechas[0].set_date(date(1990, 1, 1))
    actualizar(raiz)


def iniciar_sesion(raiz, usuario, password):
    mostrar_login(raiz)
    actualizar(raiz)
    campos = entradas(raiz)
    assert len(campos) == 2, "La pantalla de acceso debe tener usuario y contraseña"
    campos[0].insert(0, usuario)
    campos[1].insert(0, password)
    boton(raiz, "Iniciar sesión").invoke()
    actualizar(raiz)


def capturar_pantalla(raiz, nombre):
    """Guarda una captura de la ventana real dibujada por Tkinter."""
    actualizar(raiz)
    destino = BASE / "qa_artifacts"
    destino.mkdir(exist_ok=True)
    x, y = raiz.winfo_rootx(), raiz.winfo_rooty()
    ancho, alto = raiz.winfo_width(), raiz.winfo_height()
    assert ancho >= 600 and alto >= 500, "Ventana demasiado pequeña"
    ImageGrab.grab(bbox=(x, y, x + ancho, y + alto)).save(destino / f"{nombre}.png")
    print(f"CAPTURA: {nombre}.png", flush=True)


def ejecutar(nombre, accion):
    try:
        accion()
    except Exception:
        print(f"FAIL: {nombre}", flush=True)
        raise
    print(f"OK: {nombre}", flush=True)


def main():
    original = Path.cwd()
    with tempfile.TemporaryDirectory(prefix="rentacar-gui-") as temporal:
        tmp = Path(temporal)
        (tmp / "datos").mkdir()
        (tmp / "recursos").symlink_to(BASE / "recursos", target_is_directory=True)
        os.chdir(tmp)
        os.environ["RENTACAR_ADMIN_PASSWORD"] = ADMIN_PASSWORD

        raiz = None
        try:
            crear_admin_general()
            assert (tmp / "datos" / "usuarios.json").exists()

            raiz = tk.Tk()
            ejecutar(
                "inicio de sesión inválido",
                lambda: (
                    iniciar_sesion(raiz, "admin_general", "clave_incorrecta"),
                    (
                        None if "Inicio de sesión" in raiz.title()
                        else (_ for _ in ()).throw(AssertionError("Ingreso inválido"))
                    ),
                    (
                        None if etiquetado(raiz, "incorrecta")
                        else (_ for _ in ()).throw(AssertionError("Falta mensaje de error"))
                    )
                )
            )

            capturar_pantalla(raiz, "01-login-error")
            ejecutar(
                "ingreso correcto como administrador general",
                lambda: (
                    iniciar_sesion(raiz, "admin_general", ADMIN_PASSWORD),
                    (
                        None if "administrativo" in raiz.title().lower()
                        else (_ for _ in ()).throw(AssertionError("No abrió panel admin"))
                    ),
                    boton(raiz, "Administradores"),
                    boton(raiz, "Gestión de autos")
                )
            )

            capturar_pantalla(raiz, "02-menu-admin")
            def validar_autos():
                boton(raiz, "Gestión de autos").invoke()
                actualizar(raiz)
                assert "Gestión de autos" in raiz.title()
                assert etiquetado(raiz, "No se encontraron autos")
                volver = boton(raiz, "Volver al menú")
                margen_izq = volver.winfo_rootx() - raiz.winfo_rootx()
                assert margen_izq >= 0
                assert (
                    margen_izq + volver.winfo_width() <= raiz.winfo_width() - 8
                ), "El botón Volver al menú se corta en el borde derecho"
                capturar_pantalla(raiz, "03-autos-vacios")
                boton(raiz, "Volver al menú").invoke()
                actualizar(raiz)
                assert "administrativo" in raiz.title().lower()
            ejecutar("panel de vehículos sin registros", validar_autos)

            def alta_administrador():
                boton(raiz, "Administradores").invoke()
                actualizar(raiz)
                assert "Gestión de administradores" in raiz.title()
                boton(raiz, "Agregar").invoke()
                actualizar(raiz)
                preparar_formulario(
                    raiz, "adminsecundario", SECOND_ADMIN_PASSWORD
                )
                boton(raiz, "Crear cuenta").invoke()
                actualizar(raiz)
                datos = json.loads(
                    (tmp / "datos" / "usuarios.json").read_text(encoding="utf-8")
                )
                nuevo = datos["adminsecundario"]
                assert nuevo["tipo"] == "admin"
                assert nuevo["contraseña"] != SECOND_ADMIN_PASSWORD
                assert verificar_contrasena(
                    SECOND_ADMIN_PASSWORD, nuevo["contraseña"]
                )
                capturar_pantalla(raiz, "04-registro-admin")
            ejecutar("alta de administrador desde el panel", alta_administrador)
            raiz.destroy()
            raiz = None

            raiz = tk.Tk()
            def alta_cliente():
                mostrar_login(raiz)
                actualizar(raiz)
                boton(raiz, "Registrarse").invoke()
                actualizar(raiz)
                preparar_formulario(raiz, "clienteprueba", CLIENT_PASSWORD)
                boton(raiz, "Crear cuenta").invoke()
                actualizar(raiz)
                datos = json.loads(
                    (tmp / "datos" / "usuarios.json").read_text(encoding="utf-8")
                )
                nuevo = datos["clienteprueba"]
                assert nuevo["tipo"] == "cliente"
                assert verificar_contrasena(CLIENT_PASSWORD, nuevo["contraseña"])
                capturar_pantalla(raiz, "05-registro-cliente")
            ejecutar("registro de cliente con contraseña protegida", alta_cliente)
            raiz.destroy()
            raiz = None

            raiz = tk.Tk()
            def menu_cliente():
                iniciar_sesion(raiz, "clienteprueba", CLIENT_PASSWORD)
                assert "Alquiler de autos" in raiz.title()
                boton(raiz, "Mis reservas")
                boton(raiz, "Buscar")
                cerrar = boton(raiz, "Cerrar sesión")
                titulos = [
                    w for w in widgets(raiz)
                    if isinstance(w, tk.Label)
                    and str(w.cget("text")).startswith("Seleccioná entrega")
                ]
                assert len(titulos) == 1
                assert (
                    titulos[0].winfo_rootx() + titulos[0].winfo_width()
                    <= cerrar.winfo_rootx() - 8
                ), "El título del calendario se superpone con Cerrar sesión"
                capturar_pantalla(raiz, "06-menu-cliente")
                assert not any(
                    w.cget("text") == "Administradores"
                    for w in widgets(raiz)
                    if isinstance(w, tk.Button)
                )
            ejecutar("ingreso y menú de cliente", menu_cliente)

            def verificar_fechas_sin_seleccionar():
                boton(raiz, "Buscar").invoke()
                actualizar(raiz)
                assert etiquetado(raiz, "Seleccioná ambas fechas")
                capturar_pantalla(raiz, "07-fechas-faltantes")
            ejecutar("aviso al buscar sin elegir fechas", verificar_fechas_sin_seleccionar)

            def historial_vacio():
                boton(raiz, "Mis reservas").invoke()
                actualizar(raiz)
                assert raiz.title() == "Mis reservas"
                # La interfaz carga el listado con after(100).
                time.sleep(0.16)
                actualizar(raiz)
                assert etiquetado(raiz, "No hay reservas para mostrar.")
                volver = boton(raiz, "Volver al menú")
                assert (
                    volver.winfo_rootx() - raiz.winfo_rootx()
                    + volver.winfo_width() <= raiz.winfo_width()
                ), "El botón Volver se corta en Mis reservas"
                capturar_pantalla(raiz, "08-mis-reservas-vacias")
                volver.invoke()
                actualizar(raiz)
                assert "Alquiler de autos" in raiz.title()
            ejecutar("historial de reservas sin registros", historial_vacio)

            def buscar_autos_sin_registros():
                from servicios.gestion_usuarios import cargar_usuarios
                from interfaces.cliente.buscar_auto import mostrar_buscar_autos

                usuario = next(
                    u for u in cargar_usuarios()
                    if u.usuario == "clienteprueba"
                )
                inicio = date.today() + timedelta(days=1)
                fin = inicio + timedelta(days=2)
                mostrar_buscar_autos(usuario, raiz, inicio, fin)
                actualizar(raiz)
                assert raiz.title() == "Buscar autos"
                volver = boton(raiz, "Volver al menú")
                assert (
                    volver.winfo_rootx() - raiz.winfo_rootx()
                    + volver.winfo_width() <= raiz.winfo_width()
                ), "El botón Volver se corta en Buscar autos"
                capturar_pantalla(raiz, "09-buscador-autos-vacio")
                volver.invoke()
                actualizar(raiz)
                assert "Alquiler de autos" in raiz.title()
            ejecutar("buscador de autos sin registros", buscar_autos_sin_registros)

            print("RESULTADO: 9 recorridos de interfaz aprobados.", flush=True)

        finally:
            if raiz is not None:
                try:
                    raiz.destroy()
                except tk.TclError:
                    pass
            os.chdir(original)
            os.environ.pop("RENTACAR_ADMIN_PASSWORD", None)


if __name__ == "__main__":
    main()
