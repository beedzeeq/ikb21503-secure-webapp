from __future__ import annotations

from django.contrib.auth.signals import user_logged_in, user_logged_out, user_login_failed
from django.dispatch import receiver

from .utils import log_event


@receiver(user_logged_in)
def _on_login(sender, request, user, **kwargs):
    log_event(request, user, "LOGIN_SUCCESS", {"username": user.username})


@receiver(user_logged_out)
def _on_logout(sender, request, user, **kwargs):
    if user is not None:
        log_event(request, user, "LOGOUT", {"username": user.username})


@receiver(user_login_failed)
def _on_login_failed(sender, credentials, request, **kwargs):
    # Never log passwords. Capture attempted username only.
    username = (credentials.get("username") or "")[:150]
    log_event(request, None, "LOGIN_FAIL", {"username": username})
