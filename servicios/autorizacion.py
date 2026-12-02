"""Controles de acceso para funciones administrativas de RentaCar."""


def es_admin_general(usuario_actual):
    """Solo el administrador general activo puede gestionar administradores."""
    return (
        usuario_actual is not None
        and getattr(usuario_actual, "usuario", None) == "admin_general"
        and getattr(usuario_actual, "tipo", None) == "admin"
        and getattr(usuario_actual, "bloqueado", True) is False
    )
