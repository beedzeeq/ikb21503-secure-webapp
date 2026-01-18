from __future__ import annotations

from typing import Any

from django.http import HttpRequest

from .models import AuditLog


def _get_client_ip(request: HttpRequest) -> str | None:
    # Minimal IP extraction (sufficient for local/demo). For real deployments behind proxies,
    # configure SECURE_PROXY_SSL_HEADER and parse X-Forwarded-For carefully.
    ip = request.META.get("REMOTE_ADDR")
    return ip


def log_event(request: HttpRequest, actor, event: str, metadata: dict[str, Any] | None = None) -> None:
    """Write an audit log record.

    Avoid logging secrets, passwords, session keys, tokens, etc.
    """

    ua = (request.META.get("HTTP_USER_AGENT") or "")[:200]
    AuditLog.objects.create(
        actor=actor if getattr(actor, "is_authenticated", False) else None,
        event=event,
        ip_address=_get_client_ip(request),
        user_agent=ua,
        metadata=metadata or {},
    )
