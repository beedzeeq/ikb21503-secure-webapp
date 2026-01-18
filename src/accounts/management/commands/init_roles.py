from __future__ import annotations

from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, User


class Command(BaseCommand):
    help = "Create RBAC groups (Admin/User) and demo accounts for local testing."

    def handle(self, *args, **options):
        admin_group, _ = Group.objects.get_or_create(name="Admin")
        user_group, _ = Group.objects.get_or_create(name="User")

        admin, created = User.objects.get_or_create(username="admin", defaults={"email": "admin@example.com"})
        if created:
            admin.set_password("AdminPass!234567")
            admin.is_staff = True
            admin.is_superuser = True
            admin.save()
        admin.groups.add(admin_group)

        user, created_u = User.objects.get_or_create(username="user1", defaults={"email": "user1@example.com"})
        if created_u:
            user.set_password("UserPass!234567")
            user.save()
        user.groups.add(user_group)

        self.stdout.write(self.style.SUCCESS("RBAC groups initialized. Demo users created/ensured."))
