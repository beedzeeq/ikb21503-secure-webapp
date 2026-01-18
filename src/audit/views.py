from __future__ import annotations

from django.shortcuts import render

from core.utils import admin_required

from .models import AuditLog


@admin_required
def audit_list(request):
    event = (request.GET.get("event") or "").strip()
    qs = AuditLog.objects.select_related("actor")
    if event:
        qs = qs.filter(event=event)

    logs = qs[:500]  # cap for safety
    events = AuditLog.objects.values_list("event", flat=True).distinct().order_by("event")
    return render(request, "audit/list.html", {"logs": logs, "events": events, "selected": event})
