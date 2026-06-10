from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission


class Command(BaseCommand):
    help = 'Crée les rôles système : Employé, RH, Manager'

    def handle(self, *args, **kwargs):
        roles = {
            'Employé': [],
            'RH': [],
            'Manager': [],
        }

        for role_name, permissions in roles.items():
            group, created = Group.objects.get_or_create(name=role_name)
            if created:
                self.stdout.write(self.style.SUCCESS(f'✅ Rôle créé : {role_name}'))
            else:
                self.stdout.write(self.style.WARNING(f'⚠️ Rôle déjà existant : {role_name}'))