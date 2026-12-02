"""Controles de acceso para funciones administrativas de RentaCar."""


def es_administrador_activo(usuario_actual):
    """Requiere un usuario administrador que no esté bloqueado."""
    return (
        usuario_actual is not None
        and getattr(usuario_actual, "tipo", None) == "admin"
        and getattr(usuario_actual, "bloqueado", True) is False
    )


def es_admin_general(usuario_actual):
    """Solo el administrador general activo puede gestionar administradores."""
    return (
        es_administrador_activo(usuario_actual)
        and getattr(usuario_actual, "usuario", None) == "admin_general"
    )
