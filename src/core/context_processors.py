from __future__ import annotations


def rbac_flags(request):
    """Expose RBAC booleans to templates.

    Django templates intentionally restrict arbitrary method calls.
    We compute group membership here and pass a simple flag.
    """

    user = getattr(request, "user", None)
    is_admin = bool(user and user.is_authenticated and user.groups.filter(name="Admin").exists())
    return {"is_admin": is_admin}
